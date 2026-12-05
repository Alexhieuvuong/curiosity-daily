# Business Daily

One business lesson every morning, plus the day's business headlines. The pieces are
researched, written and fact-checked automatically, and a vocabulary builder grows your
business English along the way.

*(The repo is still named `curiosity-daily`: it began as a general curiosity brief and was
refocused on business case studies and project management in 2026-12.)*

Each morning's email has two parts:

1. **📰 Business headlines** (about 1 minute): 6 stories picked from the last ~36h of
   Business Insider, VnExpress International (Vietnam business), BBC Business and Knowledge
   at Wharton, each with a one-line "why it matters". Titles and links come straight from
   the feeds (`scripts/news.py`).
2. **The deep dive.** The track alternates day by day:
   - **💼 Case study** (`CASE:` lines in `interests.txt`): one real company or decision
     broken down MBA-style. Case at a glance → The situation → The decision point → What
     happened → Why it worked (or didn't), with named frameworks → If you were the CEO →
     Lessons for managers → Discussion question.
   - **📐 Project management** (`PM:` lines): one PMI/PMBOK concept or famous real project.
     The idea in one minute → How it works (with a worked example) → In a real project →
     Common mistakes → Use it on Monday (checklist) → Exam corner (a PMP-style question).

Both end with Sources and a **Vocabulary Builder** of 8–10 business/PM terms.

3. **🇻🇳 Bản tiếng Việt**: below the English, a full Vietnamese translation of the
   headlines and the deep dive (`scripts/translate.py`, `vi-translator` skill). Key terms
   keep their English in brackets on first use, e.g. *đường găng (critical path)*. Sources
   and vocabulary stay English-only. If translation fails, the English email still goes out.

## What you get each morning
- An email (via Resend) with the day's headlines and deep dive.
- A dated archive file: `daily/YYYY-MM-DD-<topic-slug>.md`.
- New terms appended to `vocab/vocab.jsonl` (one JSON row per word, Anki/Quizlet friendly).

## Choosing topics
Edit `interests.txt`, one topic per line, tagged `CASE:` or `PM:`. The text after the tag
is also the research query, so name something concrete ("Nokia decline in the smartphone
market", "Earned value management"). A line won't repeat until the rest of its track has
had a turn.

## Grounded, not fabricated
Each brief is **research-and-summary, not free invention.** Before writing, the tool
retrieves real reference text from reputable sources (`scripts/research.py`, free, no key):
**Wikipedia** for the encyclopedic overview and **OpenAlex** for peer-reviewed academic
papers (abstracts + DOI links). The
model must base every factual claim on that source material and **cite it inline as [n]**;
anything illustrative is prefixed `Illustrative:`; specific numbers/dates/named cases that
aren't in the sources are not allowed. The `## Sources` list is injected from the real
retrieval result — the URLs can't be fabricated by the model. If retrieval fails, the brief
falls back to a clearly-labeled first-principles mode that avoids stating specific facts.

After the draft is written, a **fact-checking supervisor pass** (`scripts/supervisor.py`, the
`fact-supervisor` skill) audits it against the sources using a severity taxonomy
(CRITICAL/MAJOR/MINOR) and an integrity gate, then **auto-revises** any unsupported or uncited
claim before the brief is sent. Pattern adapted from
[HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills). It's fail-safe:
if the review can't be parsed, the original brief is kept rather than dropped.

## Skills
Prompts live as modular, editable skill files in `skills/<name>/SKILL.md` (role → procedure →
rubric → output format), loaded by `scripts/skills.py`: `case-study-writer`, `pm-lesson-writer`,
`fact-supervisor`, `weekly-reviewer`. Tune the method by editing markdown — no code changes needed.

## Weekly vocab review
Once a week the tool emails an **active-recall review** of the past 7 days' words: a
fill-in-the-blank quiz (new sentences, not the originals) + answer key, a short
"connect-the-dots" workplace scene that reuses the words, and a clean reference list. Archived to
`weekly/YYYY-Www.md`.

## Setup
1. `pip install -r requirements.txt`
2. `cp .env.example .env` and fill in `API_KEY` (DeepSeek) and `RESEND_API_KEY` (Resend).
3. Edit `interests.txt` to taste.

## Run
```bash
python scripts/main.py --dry-run            # daily brief: generate & print only
python scripts/main.py                       # daily brief: save + log vocab + email + record
python scripts/weekly_review.py --dry-run    # weekly review: generate & print only
python scripts/weekly_review.py              # weekly review: save + email
```
The daily run is skipped if a topic was already generated today; the weekly run is skipped
if a review for the current ISO week already exists (set `FORCE_RUN=1` to override either).

## Daily automation (GitHub Actions)
`.github/workflows/daily.yml` runs once each morning (~07:00 Rome, DST-safe twin cron) and
commits the brief + vocab + state back to the repo. Configure on the repo:
- **Secrets:** `API_KEY`, `RESEND_API_KEY`
- **Variables:** `EMAIL_TO` (the Resend account owner address), optional `API_BASE_URL`,
  `API_MODEL`, `EMAIL_FROM`

`.github/workflows/weekly.yml` runs every Sunday morning (~08:00 Rome) and emails the
weekly vocab review, committing `weekly/` back. Same secrets/variables.

Trigger a test run of either from the Actions tab ("Run workflow") — manual runs force generation.

## Using Claude instead of DeepSeek
Set repo Variables `API_BASE_URL=https://openrouter.ai/api/v1` and
`API_MODEL=anthropic/claude-3.5-sonnet` (any OpenAI-compatible endpoint works).

## Layout
```
scripts/main.py          daily orchestrator
scripts/topics.py        CASE/PM track alternation + seen-topic state
scripts/news.py          business headlines from RSS feeds
scripts/translate.py     Vietnamese version appended below the English
scripts/research.py      fetch real sources: Wikipedia + academic papers (OpenAlex)
scripts/generate.py      build case study / PM lesson + vocab (grounded, cited, supervised)
scripts/supervisor.py    fact-check pass — audits vs sources, auto-revises
scripts/skills.py        load skills/<name>/SKILL.md prompts
skills/                  modular skill prompts (case-study-writer, pm-lesson-writer, vi-translator, fact-supervisor, weekly-reviewer)
scripts/weekly_review.py weekly active-recall vocab review
scripts/llm.py           shared DeepSeek/OpenAI-compatible call (retry/backoff)
scripts/vocab_log.py     append + load words in vocab/vocab.jsonl
scripts/email_brief.py   Resend delivery
interests.txt            topic pool (CASE: / PM: lines)
daily/                   dated brief archive
weekly/                  weekly review archive (YYYY-Www.md)
vocab/vocab.jsonl        cumulative vocabulary log
data/seen_topics.json    covered topics (prevents repeats)
```

## License
MIT — see [LICENSE](LICENSE). The modular-skill *pattern* under `skills/` is adapted from
[HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills).
