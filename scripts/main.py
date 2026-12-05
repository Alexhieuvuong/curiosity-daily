"""
main.py — Business Daily orchestrator.

Flow:
  1. Load the topic pool (interests.txt) + already-covered topics (state).
  2. Pick today's track (alternates CASE / PM) and a fresh topic within it.
  3. Research it, then generate a case study or PM lesson + vocabulary (generate.py),
     and prepend a short "Business headlines" section from RSS feeds (news.py).
     A Vietnamese translation is appended below the English (translate.py).
  4. Save the brief to daily/YYYY-MM-DD-<slug>.md.
  5. Append the day's words to vocab/vocab.jsonl.
  6. Record the topic in data/seen_topics.json.
  7. Email the brief via Resend.

Run:  python scripts/main.py            (full run)
      python scripts/main.py --dry-run  (generate & print only; no save/email/state)

A run is skipped if a topic was already generated today, so the twin-cron's second
tick never double-posts. Set FORCE_RUN=1 (workflow_dispatch does this) to override.
"""

import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load a local .env for convenient local runs (CI provides env vars directly).
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(ROOT, ".env"))
except ImportError:
    pass

from topics import (  # noqa: E402  (import after dotenv load is intentional)
    load_interests, load_seen, already_done_today, recent_topic_titles,
    pick_area, parse_area, append_seen, slugify, today_str,
)
from news import headlines_section  # noqa: E402
from translate import add_vietnamese  # noqa: E402
from research import fetch_sources  # noqa: E402
from generate import generate  # noqa: E402
from vocab_log import append_vocab  # noqa: E402
from email_brief import send_email  # noqa: E402

DAILY_DIR = os.path.join(ROOT, "daily")
TRACK_ICON = {"CASE": "\U0001F4BC", "PM": "\U0001F4D0"}  # briefcase / triangular ruler


def main():
    ap = argparse.ArgumentParser(description="Generate the daily Business Daily email.")
    ap.add_argument("--dry-run", action="store_true",
                    help="generate and print only; do not save, email, or update state")
    args = ap.parse_args()

    date_str = today_str()
    areas = load_interests()
    seen = load_seen()

    force = os.environ.get("FORCE_RUN") == "1"
    if not args.dry_run and not force and already_done_today(seen, date_str):
        print(f"Already generated a topic for {date_str} — skipping.")
        return

    area = pick_area(areas, seen)
    recent = recent_topic_titles(seen, 30)
    track, query = parse_area(area)
    print(f"Track: {track}  Topic seed: {query}")

    sources = fetch_sources(query)
    print(f"Researched {len(sources)} source(s): {[s['title'] for s in sources]}")

    topic, body, vocab = generate(track, query, recent, date_str, sources)
    print(f"Topic: {topic}  ({len(vocab)} vocab words)")

    # Headlines go first: a 1-minute scan, then the deep dive. Never blocks the email.
    try:
        news_md = headlines_section()
    except Exception as e:
        print(f"[news] skipped: {e}")
        news_md = ""
    if news_md:
        body = news_md + "\n---\n\n" + body

    # Vietnamese version below the English one (headlines + deep dive). Fails soft.
    body = add_vietnamese(body)

    if args.dry_run:
        print("\n" + "=" * 70 + "\n")
        print(body)
        print("\n[dry-run] not saving, emailing, or updating state.")
        return

    os.makedirs(DAILY_DIR, exist_ok=True)
    path = os.path.join(DAILY_DIR, f"{date_str}-{slugify(topic)}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)
    print(f"Saved {path}")

    n = append_vocab(vocab, topic, date_str)
    print(f"Logged {n} vocab words to vocab/vocab.jsonl")

    append_seen(seen, topic, area, date_str)

    icon = TRACK_ICON.get(track, TRACK_ICON["CASE"])
    sent = send_email(f"{icon} Business Daily · {topic}", body)
    if not sent:
        # The brief is saved and state is recorded; only delivery failed. Exit non-zero
        # so the workflow (which still commits the brief) surfaces a failure notification.
        print("::error::Brief generated and saved, but email delivery failed.")
        sys.exit(1)
    print("Done.")


if __name__ == "__main__":
    main()
