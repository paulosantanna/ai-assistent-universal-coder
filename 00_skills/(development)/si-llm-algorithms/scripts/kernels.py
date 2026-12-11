"""Stdlib reference kernels. They are not a training run and not a model."""

from __future__ import annotations

import math


def softmax(row: list[float]) -> list[float]:
    if any(math.isinf(value) and value > 0 for value in row):
        raise ValueError("positive infinity in softmax")
    finite = [value for value in row if value != float("-inf")]
    if not finite:
        raise ValueError("empty softmax")
    peak = max(finite)
    exps = [0.0 if value == float("-inf") else math.exp(value - peak) for value in row]
    total = sum(exps)
    return [value / total for value in exps]


def scaled_dot_product(
    query: list[list[float]],
    key: list[list[float]],
    value: list[list[float]],
    causal: bool = False,
) -> tuple[list[list[float]], list[list[float]]]:
    if not query or not key or not value:
        raise ValueError("empty tensors")
    width = len(query[0])
    if any(len(row) != width for row in query + key):
        raise ValueError("query/key width")
    if len(key) != len(value) or any(len(row) != len(value[0]) for row in value):
        raise ValueError("value shape")
    scale = math.sqrt(width)
    weights: list[list[float]] = []
    outputs: list[list[float]] = []
    for index, q_row in enumerate(query):
        scores = []
        for key_index, k_row in enumerate(key):
            if causal and key_index > index:
                scores.append(float("-inf"))
            else:
                scores.append(sum(left * right for left, right in zip(q_row, k_row)) / scale)
        row_weights = softmax(scores)
        weights.append(row_weights)
        outputs.append(
            [
                sum(row_weights[key_index] * value[key_index][column] for key_index in range(len(value)))
                for column in range(len(value[0]))
            ]
        )
    return outputs, weights


def rotate2(x: float, y: float, theta: float) -> tuple[float, float]:
    """2D rotation used by the RoPE construction. Norm must be preserved."""
    cosine = math.cos(theta)
    sine = math.sin(theta)
    return (x * cosine - y * sine, x * sine + y * cosine)


def most_frequent_pair(tokens: list[str]) -> tuple[str, str] | None:
    """One BPE count step. Ties break by the pair itself so the result is stable."""
    counts: dict[tuple[str, str], int] = {}
    for left, right in zip(tokens, tokens[1:]):
        pair = (left, right)
        counts[pair] = counts.get(pair, 0) + 1
    if not counts:
        return None
    return min(counts.items(), key=lambda item: (-item[1], item[0]))[0]


def merge_pair(tokens: list[str], pair: tuple[str, str]) -> list[str]:
    merged: list[str] = []
    index = 0
    while index < len(tokens):
        if index + 1 < len(tokens) and (tokens[index], tokens[index + 1]) == pair:
            merged.append(pair[0] + pair[1])
            index += 2
        else:
            merged.append(tokens[index])
            index += 1
    return merged
