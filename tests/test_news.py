"""Tests for news.py feed parsing / rendering — no network, no LLM."""

from datetime import datetime, timezone

import news

RSS = b"""<?xml version="1.0"?><rss><channel><title>Feed</title>
<item><title>Vietnam exports rise</title><link>https://ex.com/a</link>
<description><![CDATA[<p>Exports &amp; imports grew.</p>]]></description>
<pubDate>Sat, 05 Dec 2026 03:00:00 +0700</pubDate></item>
<item><title>No link</title><link></link></item>
</channel></rss>"""

ATOM = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><title>Chipmaker shares slide</title><updated>2026-12-05T20:03:59Z</updated>
<id>https://ex.com/b</id><link href="https://ex.com/b-link"/>
<content type="html">&lt;p&gt;Shares fell.&lt;/p&gt;</content></entry></feed>"""


def test_parse_rss():
    items = news.parse_feed(RSS, "VN")
    assert len(items) == 1                       # item without a link is dropped
    i = items[0]
    assert i["title"] == "Vietnam exports rise" and i["url"] == "https://ex.com/a"
    assert i["summary"] == "Exports & imports grew."
    assert i["published"] == datetime(2026, 12, 4, 20, 0, tzinfo=timezone.utc)


def test_parse_atom_uses_link_element():
    items = news.parse_feed(ATOM, "BI")
    assert items[0]["url"] == "https://ex.com/b-link"
    assert items[0]["summary"] == "Shares fell."
    assert items[0]["published"].year == 2026


def test_parse_garbage_returns_empty():
    assert news.parse_feed(b"<not xml", "X") == []


def test_fallback_round_robins_sources():
    items = [{"source": "A", "title": f"a{k}", "url": "u"} for k in range(3)] + \
            [{"source": "B", "title": "b0", "url": "u"}]
    titles = [i["title"] for i, _ in news._fallback(items, 3)]
    assert titles == ["a0", "b0", "a1"]


def test_render_empty_and_populated():
    assert news.render([]) == ""
    md = news.render([({"title": "T", "url": "https://x", "source": "S"}, "Why.")])
    assert "## \U0001F4F0 Business headlines" in md
    assert "- **[T](https://x)** — _S_" in md and "  Why." in md
