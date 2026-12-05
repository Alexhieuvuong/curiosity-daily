"""
translate.py — append a Vietnamese version of the day's email below the English one.

Translates the reader-facing part (headlines + case study / PM lesson — everything before
`## Sources`) with the `vi-translator` skill. Sources and the Vocabulary Builder stay
English-only (the vocab exists to learn English). Fails soft: on any error the English
body is returned unchanged.
"""

import re

from llm import chat
from skills import load_skill

VI_HEADER = "# \U0001F1FB\U0001F1F3 Bản tiếng Việt"
_SOURCES = re.compile(r"^##\s+Sources\b", re.MULTILINE)
_FOOTER = re.compile(r"\n---\n\*Business Daily ·[^\n]*\*\s*$")


def english_part(body):
    """The text to translate: everything before the `## Sources` heading."""
    m = _SOURCES.search(body)
    return (body[: m.start()] if m else body).strip()


def insert_vietnamese(body, vi_md):
    """Place the Vietnamese section after the English content, before the footer."""
    section = f"\n\n---\n\n{VI_HEADER}\n\n{vi_md.strip()}\n"
    m = _FOOTER.search(body)
    if m:
        return body[: m.start()].rstrip() + section + body[m.start():]
    return body.rstrip() + section


def _strip_fences(text):
    m = re.fullmatch(r"\s*```(?:markdown|md)?\s*\n(.*)\n```\s*", text, re.DOTALL)
    return m.group(1) if m else text


def add_vietnamese(body):
    source = english_part(body)
    if not source:
        return body
    try:
        vi, _model = chat(load_skill("vi-translator"), source, temperature=0.3)
    except Exception as e:
        print(f"[translate] failed ({e}) — sending English only.")
        return body
    vi = _strip_fences(vi).strip()
    # Guard against a truncated or refused translation: it should be roughly as long
    # as the source (Vietnamese runs about as long as English or longer).
    if len(vi) < 0.5 * len(source):
        print(f"[translate] output too short ({len(vi)} vs {len(source)} chars) — skipped.")
        return body
    print(f"[translate] added Vietnamese version ({len(vi)} chars).")
    return insert_vietnamese(body, vi)
