"""
news.py — a short "Business headlines" section from free RSS/Atom feeds.

Pulls the last ~36h of items from a few business feeds (global + Vietnam), asks the LLM to
pick the most business-relevant few and add a one-line "why it matters" written ONLY from
each item's own feed summary, then renders Markdown. Titles and links always come from the
feed itself (never model-written). Everything fails soft: a dead feed is skipped, an LLM
failure falls back to the newest items per feed, and no items at all -> empty section.
"""

import html
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

import requests

from llm import chat

FEEDS = [
    ("Business Insider", "https://feeds.businessinsider.com/custom/all"),
    ("VnExpress International", "https://e.vnexpress.net/rss/business.rss"),
    ("BBC Business", "https://feeds.bbci.co.uk/news/business/rss.xml"),
    ("Knowledge at Wharton", "https://knowledge.wharton.upenn.edu/feed/"),
]
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; business-daily/1.0; personal reading digest)"}
MAX_AGE_HOURS = 36
PER_FEED = 15
PICK = 6

_ATOM = "{http://www.w3.org/2005/Atom}"
_TAGS = re.compile(r"<[^>]+>")


def _clean(text, limit=300):
    text = html.unescape(_TAGS.sub(" ", html.unescape(text or "")))
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def _parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = parsedate_to_datetime(s)                       # RSS: RFC 822
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(s.replace("Z", "+00:00"))  # Atom: ISO 8601
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def parse_feed(xml_text, source):
    """Parse RSS 2.0 or Atom into [{source, title, url, summary, published}]."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return []
    items = []
    for it in root.iter("item"):                            # RSS
        items.append({
            "source": source,
            "title": _clean(it.findtext("title"), 200),
            "url": (it.findtext("link") or "").strip(),
            "summary": _clean(it.findtext("description")),
            "published": _parse_date(it.findtext("pubDate")),
        })
    for it in root.iter(f"{_ATOM}entry"):                   # Atom
        # Explicit None check: an Element with no children is falsy, so `or` would skip it.
        link = it.find(f"{_ATOM}link[@rel='alternate']")
        if link is None:
            link = it.find(f"{_ATOM}link")
        url = (link.get("href") if link is not None else None) or it.findtext(f"{_ATOM}id") or ""
        items.append({
            "source": source,
            "title": _clean(it.findtext(f"{_ATOM}title"), 200),
            "url": url.strip(),
            "summary": _clean(it.findtext(f"{_ATOM}summary") or it.findtext(f"{_ATOM}content")),
            "published": _parse_date(it.findtext(f"{_ATOM}published")
                                     or it.findtext(f"{_ATOM}updated")),
        })
    return [i for i in items if i["title"] and i["url"].startswith("http")]


def fetch_items(now=None, timeout=20):
    now = now or datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=MAX_AGE_HOURS)
    out = []
    for source, url in FEEDS:
        try:
            resp = requests.get(url, headers=HEADERS, timeout=timeout)
            resp.raise_for_status()
            items = parse_feed(resp.content, source)
        except Exception as e:
            print(f"[news] {source} failed: {e}")
            continue
        fresh = [i for i in items if i["published"] is None or i["published"] >= cutoff]
        out.extend(fresh[:PER_FEED])
        print(f"[news] {source}: {len(fresh)} fresh item(s)")
    return out


_PICK_SYSTEM = """You are the editor of a morning business briefing for a manager who wants
strategy, companies, markets, deals, leadership and the Vietnamese economy — NOT lifestyle,
personal essays, shopping, celebrity or travel stories.

From the numbered candidate headlines, pick the {n} most useful for that reader, preferring
a mix of global and Vietnam/Asia stories and no two on the same story. For each, write ONE
"why it matters" sentence (max 25 words) using ONLY facts in that item's own title and
summary — add no numbers, names or facts that are not there.

Reply with ONLY a JSON array, no prose: [{{"i": <candidate number>, "why": "<sentence>"}}]"""


def _pick_with_llm(items, n):
    cands = "\n".join(f"[{k}] ({i['source']}) {i['title']} — {i['summary']}"
                      for k, i in enumerate(items, start=1))
    raw, _model = chat(_PICK_SYSTEM.format(n=n), cands, temperature=0.2, max_tokens=1500)
    m = re.search(r"\[.*\]", raw, re.DOTALL)
    picks = json.loads(m.group(0)) if m else []
    chosen, used = [], set()
    for p in picks:
        k = p.get("i") if isinstance(p, dict) else None
        if isinstance(k, int) and 1 <= k <= len(items) and k not in used:
            used.add(k)
            chosen.append((items[k - 1], str(p.get("why", "")).strip()))
    return chosen[:n]


def _fallback(items, n):
    """Round-robin newest items across sources, no commentary."""
    by_src = {}
    for i in items:
        by_src.setdefault(i["source"], []).append(i)
    chosen = []
    while len(chosen) < n and any(by_src.values()):
        for src in list(by_src):
            if by_src[src] and len(chosen) < n:
                chosen.append((by_src[src].pop(0), ""))
    return chosen


def render(chosen):
    if not chosen:
        return ""
    lines = ["## \U0001F4F0 Business headlines", ""]
    for item, why in chosen:
        lines.append(f"- **[{item['title']}]({item['url']})** — _{item['source']}_")
        if why:
            lines.append(f"  {why}")
    return "\n".join(lines) + "\n"


def headlines_section(n=PICK):
    """Markdown for the headlines section, or "" if nothing could be fetched."""
    items = fetch_items()
    if not items:
        return ""
    try:
        chosen = _pick_with_llm(items, n)
    except Exception as e:
        print(f"[news] LLM pick failed ({e}) — using newest items.")
        chosen = []
    return render(chosen or _fallback(items, n))
