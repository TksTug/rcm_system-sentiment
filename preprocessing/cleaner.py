"""Utilities for basic text normalization/cleaning."""

import re
import string
from typing import Iterable

import emoji

_EMOTICON_PATTERN = re.compile(r"[:;][-~]?[)D(/\|pP]")
_URL_PATTERN = re.compile(r"http\S+|www\S+|https\S+", flags=re.MULTILINE)


def _punctuation_table() -> dict[int, str]:
    # keep underscore so we can preserve tokens like "giao_hang"
    return str.maketrans({p: " " for p in string.punctuation if p != "_"})


def clean_text(text: str) -> str:
    """Lowercase, drop emojis/urls/punctuation and collapse whitespace."""
    if not isinstance(text, str):
        return ""
    text = text.replace("_x000D_", " ")
    text = emoji.replace_emoji(text, replace="")
    text = _EMOTICON_PATTERN.sub("", text)
    text = text.lower()
    text = _URL_PATTERN.sub("", text)
    text = re.sub(r"(\d+)\s+([^\d\s]+)", r"\1_\2", text)
    text = text.translate(_punctuation_table())
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _remove_tail_repeat(word: str) -> str:
    return re.sub(r"(.)\1{1,}$", r"\1", word)


def normalize_repeated_chars(text: str) -> str:
    """Limit repeated tail characters in every token."""
    tokens: Iterable[str] = text.split()
    return " ".join(_remove_tail_repeat(token) for token in tokens)
