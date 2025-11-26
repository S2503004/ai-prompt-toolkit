"""Simple, local prompt evaluator.

This module provides deterministic evaluation heuristics:
- token count (split on whitespace)
- score based on desired length and presence of "good" words
"""
from typing import Dict
import math

GOOD_WORDS = {'please','thanks','thank','hello','context','detailed'}

def count_tokens(prompt: str) -> int:
    # very simple tokenizer (whitespace-based)
    return len(prompt.strip().split()) if prompt.strip() else 0

def score_by_heuristic(prompt: str) -> float:
    tokens = count_tokens(prompt)
    words = set(w.strip('.,!?').lower() for w in prompt.split())
    bonus = len(GOOD_WORDS.intersection(words)) * 0.1
    # prefer prompts between 5 and 80 tokens -> sigmoid-like scoring
    ideal = 25.0
    diff = abs(tokens - ideal)
    base = 1.0 / (1.0 + math.log1p(1+diff))
    return round(base + bonus, 4)

def evaluate_prompt(prompt: str, metadata: Dict) -> Dict:
    tokens = count_tokens(prompt)
    score = score_by_heuristic(prompt)
    meta = {'length': tokens, 'heuristic': 'length+good_words'}
    return {'tokens': tokens, 'score': score, 'meta': meta}
