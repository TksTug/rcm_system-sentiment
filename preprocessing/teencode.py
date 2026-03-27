"""Teencode normalization helpers."""

from __future__ import annotations

import csv
import string
from typing import Dict


def load_teencode_dict(path: str) -> Dict[str, str]:
    with open(path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return {
            row["Teencode"].strip(): row["Meaning"].strip()
            for row in reader
            if row.get("Teencode") and row.get("Meaning")
        }


def normalize_teencode(text: str, teencode_dict: Dict[str, str]) -> str:
    words = text.split()
    converted: list[str] = []
    for word in words:
        core = word.strip(string.punctuation)
        if core in teencode_dict:
            new_word = word.replace(core, teencode_dict[core]).replace(" ", "_")
            converted.append(new_word)
        else:
            converted.append(word)
    return " ".join(converted)
