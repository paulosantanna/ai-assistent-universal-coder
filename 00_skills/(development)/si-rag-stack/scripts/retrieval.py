"""Deterministic retrieval helpers. They do not call a vector database."""

from __future__ import annotations


def reciprocal_rank_fusion(
    rankings: list[list[str]],
    k: int = 60,
) -> list[tuple[str, float]]:
    """Cormack, Clarke and Buettcher fusion: score(d) = sum 1/(k + rank)."""
    if k <= 0:
        raise ValueError("k must be positive")
    if not rankings:
        raise ValueError("rankings required")
    scores: dict[str, float] = {}
    for ranking in rankings:
        seen: set[str] = set()
        for rank, doc_id in enumerate(ranking, start=1):
            if doc_id in seen:
                raise ValueError("duplicate id in one ranking")
            seen.add(doc_id)
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def chunk_chars(text: str, size: int, overlap: int) -> list[str]:
    """Baseline character window. Semantic chunking is a separate spec."""
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("window")
    if text == "":
        return []
    step = size - overlap
    chunks: list[str] = []
    start = 0
    while start < len(text):
        chunks.append(text[start : start + size])
        if start + size >= len(text):
            break
        start += step
    return chunks


def citation_map(sentences: list[dict]) -> dict:
    """Each factual sentence needs chunk ids. Ungrounded facts fail the map."""
    missing = []
    for index, sentence in enumerate(sentences):
        if sentence.get("kind") != "fact":
            continue
        chunks = sentence.get("chunk_ids") or []
        if not chunks:
            missing.append(index)
    return {"ok": not missing, "ungrounded": missing}
