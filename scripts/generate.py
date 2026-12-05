"""
generate.py — produce one daily Business Daily piece + vocabulary, GROUNDED in real sources
(research.py) and FACT-CHECKED by a supervisor pass (supervisor.py) before delivery.

Two tracks, each with its own skill (system prompt):
- CASE -> `case-study-writer`  (a real business case, MBA-style breakdown)
- PM   -> `pm-lesson-writer`   (a PMI/PMBOK-style project-management lesson)

Flow:
1. Draft with the track's skill + dynamic data (user prompt).
2. Parse the TOPIC line and the trailing ```json vocab block.
3. Run the `fact-supervisor` pass on the prose (audits claims vs sources, auto-revises).
4. Inject the verified ## Sources list (real URLs, never model-written) before the Vocabulary
   Builder, add a footer.

generate() returns (topic_title, body_markdown, vocab_list).
"""

import json
import re

from llm import chat
from research import sources_prompt_block
from skills import load_skill
from supervisor import review_and_revise


SKILL_FOR_TRACK = {"CASE": "case-study-writer", "PM": "pm-lesson-writer"}

_ASK = {
    "CASE": ('Write a business case study on "{q}". If that names one company or event, '
             'make it the case; if it is a broader theme, choose ONE specific real company '
             'or decision from the material.'),
    "PM": ('Write a project-management lesson on "{q}". If it is a concept, teach it and '
           'anchor it in a real project from the material; if it names a real project, tell '
           'its story and teach the PM concepts it illustrates.'),
}


def _build_user_prompt(track, query, recent_topics, date_str, sources):
    recent_block = "\n".join(f"- {t}" for t in recent_topics) or "(none yet)"
    ask = _ASK.get(track, _ASK["CASE"]).format(q=query)
    if sources:
        grounding = (f"You have REAL reference material below (encyclopedic and academic "
                     f"sources). Base all facts on it, citing [n].\n\n"
                     f"SOURCE MATERIAL:\n{sources_prompt_block(sources)}")
    else:
        grounding = ("No external sources were retrieved. Use only broadly established "
                     "concepts; state no specific figure, date, or named fact; label any "
                     "example \"Illustrative:\".")

    return f"""Today is {date_str}. {ask}

{grounding}

Your title and angle MUST be clearly different from these recent pieces:
{recent_block}

Write it now, following your instructions exactly: the TOPIC line first, then the
sections in order, then the JSON vocabulary block."""


def generate(track, query, recent_topics, date_str, sources):
    system = load_skill(SKILL_FOR_TRACK.get(track, "case-study-writer"))
    user = _build_user_prompt(track, query, recent_topics, date_str, sources)
    # Grounded summarization, not free invention.
    raw, model = chat(system, user, temperature=0.6)

    topic, prose, vocab = _parse_raw(raw)
    prose, _report = review_and_revise(prose, sources)  # auto-revise unsupported claims
    body = _assemble(prose, sources, date_str, model)
    return topic, body, vocab


def _parse_raw(text):
    """Split raw model output into (topic, prose, vocab_list). Strips the JSON vocab block."""
    topic = "Untitled"
    lines = text.splitlines()
    if lines and lines[0].strip().upper().startswith("TOPIC:"):
        topic = lines[0].split(":", 1)[1].strip() or topic
        text = "\n".join(lines[1:]).strip()

    vocab = []
    m = re.search(r"```json\s*(.*?)\s*```", text, re.DOTALL | re.IGNORECASE)
    if m:
        try:
            parsed = json.loads(m.group(1))
            if isinstance(parsed, list):
                vocab = parsed
        except json.JSONDecodeError:
            print("  [warn] could not parse vocab JSON block — skipping vocab log.")
        text = text[: m.start()].rstrip()

    return topic, text, vocab


def _sources_section(sources):
    if not sources:
        return ("## Sources\n\n_No external sources were retrieved for this brief; it is "
                "reasoned from first principles only._\n")
    lines = ["## Sources", ""]
    for i, s in enumerate(sources, start=1):
        kind = s.get("kind")
        suffix = f" — {kind}" if kind else ""
        lines.append(f"[{i}] [{s['title']}]({s['url']}){suffix}")
    return "\n".join(lines) + "\n"


def _assemble(prose, sources, date_str, model):
    """Inject the verified Sources list before Vocabulary Builder; add the footer."""
    sources_md = _sources_section(sources)
    vb = re.search(r"^##\s+Vocabulary Builder", prose, re.MULTILINE | re.IGNORECASE)
    if vb:
        prose = prose[: vb.start()].rstrip() + "\n\n" + sources_md + "\n" + prose[vb.start():]
    else:
        prose = prose.rstrip() + "\n\n" + sources_md
    return f"{prose}\n\n---\n*Business Daily · {date_str} · grounded & fact-checked · {model}*\n"
