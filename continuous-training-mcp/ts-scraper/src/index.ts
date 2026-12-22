import axios from 'axios';
import { parse, type DefaultTreeAdapterTypes } from 'parse5';
import PQueue from 'p-queue';

interface ScrapeResult {
  url: string;
  title: string;
  content: string;
  links: string[];
  statusCode: number;
  error?: string;
  responseTimeMs: number;
}

interface BatchRequest {
  urls: string[];
  concurrency?: number;
  timeout?: number;
}

interface BatchResult {
  results: ScrapeResult[];
  totalTimeMs: number;
  succeeded: number;
  failed: number;
}

const DEFAULT_USER_AGENT = 'AEOS-ContinuousTraining-MCP/1.0 (TypeScript Scraper)';
const MAX_URLS = 100;
const MAX_CONCURRENCY = 10;
const MAX_TIMEOUT_MS = 60000;
const MAX_RESPONSE_BYTES = 2_000_000;

function normalizePositiveInteger(value: unknown, fallback: number, max: number): number {
  const parsed = Number(value ?? fallback);
  if (!Number.isFinite(parsed)) return fallback;
  return Math.min(Math.max(Math.trunc(parsed), 1), max);
}

function normalizeUrl(rawUrl: string): string | null {
  try {
    const parsed = new URL(rawUrl);
    if (parsed.protocol !== 'http:' && parsed.protocol !== 'https:') {
      return null;
    }
    parsed.hash = '';
    return parsed.toString();
  } catch {
    return null;
  }
}

const SKIPPED_TAGS = new Set(['script', 'style', 'nav', 'footer', 'header', 'aside', 'noscript']);

type Node = DefaultTreeAdapterTypes.Node;
type Element = DefaultTreeAdapterTypes.Element;

// Iterative walk: a hostile page with deep nesting must not overflow the call stack.
function walk(root: Node, visit: (node: Node) => boolean): void {
  const stack: Node[] = [root];
  while (stack.length > 0) {
    const node = stack.pop() as Node;
    if (!visit(node) || !('childNodes' in node)) continue;
    for (let i = node.childNodes.length - 1; i >= 0; i -= 1) stack.push(node.childNodes[i]);
  }
}

export function extractContent(html: string, url: string): ScrapeResult {
  const startTime = Date.now();
  const document = parse(html);

  let titleNode: Element | undefined;
  let body: Element | undefined;
  walk(document, (node) => {
    if (node.nodeName === 'title') titleNode ??= node as Element;
    if (node.nodeName === 'body') body ??= node as Element;
    return true;
  });

  const textOf = (root: Node): string => {
    const parts: string[] = [];
    walk(root, (node) => {
      if (node.nodeName === '#text') parts.push((node as DefaultTreeAdapterTypes.TextNode).value);
      return !SKIPPED_TAGS.has(node.nodeName);
    });
    return parts.join('');
  };

  const links: string[] = [];
  walk(document, (node) => {
    if (SKIPPED_TAGS.has(node.nodeName)) return false;
    if (node.nodeName === 'a') {
      const href = (node as Element).attrs.find((attr) => attr.name === 'href')?.value;
      if (href && href.startsWith('http')) links.push(href);
    }
    return true;
  });

  return {
    url,
    title: titleNode ? textOf(titleNode).trim() : '',
    content: body ? textOf(body).replace(/\s+/g, ' ').trim().substring(0, 100000) : '',
    links: links.slice(0, 100),
    statusCode: 200,
    responseTimeMs: Date.now() - startTime,
  };
}

async function scrapeSingle(url: string, timeout: number = 30000): Promise<ScrapeResult> {
  const startTime = Date.now();
  const normalizedUrl = normalizeUrl(url);
  if (!normalizedUrl) {
    return {
      url,
      title: '',
      content: '',
      links: [],
      statusCode: 0,
      error: 'Unsupported or invalid URL',
      responseTimeMs: Date.now() - startTime,
    };
  }

  try {
    const response = await axios.get(normalizedUrl, {
      timeout,
      headers: {
        'User-Agent': DEFAULT_USER_AGENT,
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
      },
      maxRedirects: 5,
      maxContentLength: MAX_RESPONSE_BYTES,
      maxBodyLength: MAX_RESPONSE_BYTES,
      responseType: 'text',
    });

    const result = extractContent(response.data, normalizedUrl);
    result.statusCode = response.status;
    result.responseTimeMs = Date.now() - startTime;
    return result;
  } catch (error: any) {
    return {
      url,
      title: '',
      content: '',
      links: [],
      statusCode: error?.response?.status || 0,
      error: error?.message || 'Unknown error',
      responseTimeMs: Date.now() - startTime,
    };
  }
}

async function scrapeBatch(request: BatchRequest): Promise<BatchResult> {
  const startTime = Date.now();
  const concurrency = normalizePositiveInteger(request.concurrency, 5, MAX_CONCURRENCY);
  const timeout = normalizePositiveInteger(request.timeout, 30000, MAX_TIMEOUT_MS);

  const queue = new PQueue({ concurrency });
  const results: ScrapeResult[] = [];

  const urls = Array.isArray(request.urls) ? request.urls.slice(0, MAX_URLS) : [];
  const tasks = urls.map((url) =>
    queue.add(async () => {
      const result = await scrapeSingle(url, timeout);
      return result;
    })
  );

  const settled = await Promise.allSettled(tasks);
  for (const result of settled) {
    if (result.status === 'fulfilled') {
      if (result.value) results.push(result.value);
    }
  }

  return {
    results,
    totalTimeMs: Date.now() - startTime,
    succeeded: results.filter((r) => !r.error).length,
    failed: results.filter((r) => r.error).length,
  };
}

async function main() {
  const input = process.argv[2];
  if (!input) {
    const chunks: string[] = [];
    for await (const chunk of process.stdin) {
      chunks.push(chunk.toString());
    }
    const inputData = chunks.join('');
    if (!inputData.trim()) {
      console.error(JSON.stringify({ error: 'No input provided' }));
      process.exit(1);
    }
    try {
      const request: BatchRequest = JSON.parse(inputData);
      const result = await scrapeBatch(request);
      console.log(JSON.stringify(result));
    } catch (e: any) {
      console.error(JSON.stringify({ error: e.message }));
      process.exit(1);
    }
  } else {
    try {
      const request: BatchRequest = JSON.parse(input);
      const result = await scrapeBatch(request);
      console.log(JSON.stringify(result));
    } catch (e: any) {
      console.error(JSON.stringify({ error: e.message }));
      process.exit(1);
    }
  }
}

main().catch((e) => {
  console.error(JSON.stringify({ error: e.message }));
  process.exit(1);
});
