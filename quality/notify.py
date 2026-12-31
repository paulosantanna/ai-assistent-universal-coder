"""Keep one maintenance issue in step with the daily TLC run; never edits repository files."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

TITLE = 'TLC daily maintenance needs attention'


def gh(*args):
    return subprocess.run(['gh', *args], capture_output=True, text=True, encoding='utf-8', check=True).stdout


def evidence(folder, run_id):
    """Reports from the prepare job; empty when it failed before producing them."""
    try:
        gh('run', 'download', run_id, '--name', 'tlc-upstream-evidence-'+run_id, '--dir', str(folder))
    except subprocess.CalledProcessError as exc:
        print('::warning::Run evidence unavailable: '+exc.stderr.strip().replace('\n', ' ')[:300])
    result = {}
    for name in ['upstream', 'report']:
        path = folder/(name+'.json')
        result[name] = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}
    return result


def findings(results, data):
    upstream = data['upstream']
    lines = []
    for job, result in results.items():
        if result == 'failure':
            lines.append('job '+job+' failed')
    if upstream.get('status') == 'FAIL':
        lines.append('upstream: '+str(upstream.get('reason')))
    lines += ['gate: '+str(e.get('code'))+' '+str(e.get('path') or e.get('detail') or '') for e in data['report'].get('errors', [])]
    lines += ['held skill: '+str(item['name'])+': '+str(item['reason']) for item in upstream.get('held', [])]
    return lines


def body(lines, run_url):
    # A code block keeps upstream-derived text from mentioning people or rendering links.
    text = '\n'.join(lines).replace('`', "'")[:20000]
    return ('The automatic maintenance could not resolve everything on its own.\n\n```text\n'+text+'\n```\n\n'
            'Latest run: '+run_url+'\n\nThis issue is rewritten on each run and closes itself once the run is clean.\n')


def sync(results, data, run_url):
    if not set(results.values()) & {'success', 'failure'}:
        return 'ignored'
    lines = findings(results, data)
    found = json.loads(gh('issue', 'list', '--state', 'open', '--author', 'app/github-actions', '--limit', '100', '--json', 'number,title'))
    number = next((str(i['number']) for i in found if i['title'] == TITLE), None)
    if not lines and all(result == 'success' for result in results.values()):
        if number:
            gh('issue', 'close', number, '--comment', 'Resolved by '+run_url)
            return 'closed'
        return 'clean'
    if not lines:
        return 'ignored'
    if number:
        gh('issue', 'edit', number, '--body', body(lines, run_url))
        return 'updated'
    gh('issue', 'create', '--title', TITLE, '--body', body(lines, run_url))
    return 'created'


def main():
    results = {'prepare': os.environ['PREPARE_RESULT'], 'publish': os.environ['PUBLISH_RESULT']}
    with tempfile.TemporaryDirectory() as folder:
        data = evidence(Path(folder), os.environ['GITHUB_RUN_ID'])
        print('Maintenance issue: '+sync(results, data, os.environ['RUN_URL']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
