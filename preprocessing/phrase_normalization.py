"""Normalize multi-word phrases using a CSV dictionary."""

from __future__ import annotations

import csv
import re
from typing import Dict


def load_phrase_normalization_dict(path: str) -> Dict[str, str]:
    rules: Dict[str, str] = {}
    with open(path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            phrase = row.get("Phrase")
            normalized = row.get("Normalized")
            if phrase and normalized:
                rules[phrase.strip()] = normalized.strip()
    return rules


def normalize_phrases_in_text(text: str, phrase_rules: Dict[str, str]) -> str:
    for phrase, normalized in sorted(
        phrase_rules.items(),
        key=lambda item: len(item[0]),
        reverse=True,
    ):
        pattern = rf"\b{re.escape(phrase)}\b"
        text = re.sub(pattern, normalized, text)
    return text
