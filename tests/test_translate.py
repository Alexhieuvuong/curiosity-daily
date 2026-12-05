"""Tests for translate.py placement helpers — no LLM calls."""

import translate

BODY = ("## \U0001F4F0 Business headlines\n- **[T](https://x)** — _S_\n\n---\n\n"
        "# Title\n\n## The situation\nText [1].\n\n"
        "## Sources\n\n[1] [Src](https://s)\n\n## Vocabulary Builder\n1. **term**\n\n"
        "---\n*Business Daily · 2026-12-05 · grounded & fact-checked · deepseek-chat*\n")


def test_english_part_stops_before_sources():
    part = translate.english_part(BODY)
    assert part.startswith("## \U0001F4F0 Business headlines")
    assert part.endswith("Text [1].")
    assert "Sources" not in part and "Vocabulary" not in part


def test_insert_vietnamese_goes_before_footer():
    out = translate.insert_vietnamese(BODY, "# Tiêu đề\nNội dung [1].")
    assert out.index("## Vocabulary Builder") < out.index(translate.VI_HEADER)
    assert out.index(translate.VI_HEADER) < out.index("*Business Daily ·")
    assert out.rstrip().endswith("deepseek-chat*")


def test_insert_vietnamese_without_footer_appends():
    out = translate.insert_vietnamese("# T\nBody", "Nội dung")
    assert out.rstrip().endswith("Nội dung")


def test_strip_fences():
    assert translate._strip_fences("```markdown\n# A\n```") == "# A"
    assert translate._strip_fences("# A") == "# A"


def test_add_vietnamese_fails_soft(monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("api down")
    monkeypatch.setattr(translate, "chat", boom)
    assert translate.add_vietnamese(BODY) == BODY


def test_add_vietnamese_rejects_truncated(monkeypatch):
    monkeypatch.setattr(translate, "chat", lambda *a, **k: ("ngắn", "m"))
    assert translate.add_vietnamese(BODY) == BODY
