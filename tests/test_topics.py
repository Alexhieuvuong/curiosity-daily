"""Tests for topics.py — slug generation, the daily guard, and area de-weighting."""

import topics


# --- slugify --------------------------------------------------------------

def test_slugify_basic():
    assert topics.slugify("The Hidden Clock") == "the-hidden-clock"


def test_slugify_strips_accents_and_punctuation():
    assert topics.slugify("Café: München & Co.!") == "cafe-munchen-co"


def test_slugify_truncates_to_60_chars():
    slug = topics.slugify("word " * 40)
    assert len(slug) <= 60


def test_slugify_empty_falls_back_to_topic():
    assert topics.slugify("!!!") == "topic"
    assert topics.slugify("") == "topic"


# --- already_done_today ---------------------------------------------------

def test_already_done_today_true_when_date_present():
    seen = [{"date": "2026-07-01", "topic": "A"}, {"date": "2026-07-02", "topic": "B"}]
    assert topics.already_done_today(seen, "2026-07-02") is True


def test_already_done_today_false_when_absent():
    seen = [{"date": "2026-07-01", "topic": "A"}]
    assert topics.already_done_today(seen, "2026-07-02") is False


def test_already_done_today_empty_state():
    assert topics.already_done_today([], "2026-07-02") is False


# --- pick_area (recent-area de-weighting) ---------------------------------

def test_pick_area_avoids_recent_areas():
    areas = ["econ", "physics", "history"]
    # Recent window will include the last areas; "history" is the only fresh one.
    seen = [{"area": "econ"}, {"area": "physics"}]
    picked = {topics.pick_area(areas, seen) for _ in range(50)}
    assert picked == {"history"}


def test_pick_area_falls_back_when_all_recent():
    areas = ["only-one"]
    seen = [{"area": "only-one"}]
    # With a single area there is nothing fresh; it must still return that area.
    assert topics.pick_area(areas, seen) == "only-one"


# --- tracks (CASE / PM alternation) ----------------------------------------

def test_parse_area_tags_and_default():
    assert topics.parse_area("PM: Critical path method") == ("PM", "Critical path method")
    assert topics.parse_area("case: Nokia") == ("CASE", "Nokia")
    assert topics.parse_area("Nokia decline") == ("CASE", "Nokia decline")
    # A colon that isn't a known tag stays part of the query.
    assert topics.parse_area("Apple: the 1997 turnaround") == ("CASE", "Apple: the 1997 turnaround")


def test_pick_area_alternates_tracks():
    areas = ["CASE: A", "CASE: B", "PM: X", "PM: Y"]
    assert topics.track_of(topics.pick_area(areas, [{"area": "CASE: A"}])) == "PM"
    assert topics.track_of(topics.pick_area(areas, [{"area": "PM: X"}])) == "CASE"
    # Legacy untagged history counts as CASE -> next is PM.
    assert topics.track_of(topics.pick_area(areas, [{"area": "Monetary policy"}])) == "PM"
    # Empty history starts with a case study.
    assert topics.track_of(topics.pick_area(areas, [])) == "CASE"


def test_pick_area_no_repeat_within_track():
    areas = ["CASE: A", "CASE: B", "CASE: C", "PM: X"]
    seen = [{"area": "CASE: A"}, {"area": "PM: X"}, {"area": "CASE: B"}, {"area": "PM: X"}]
    picked = {topics.pick_area(areas, seen) for _ in range(50)}
    assert picked == {"CASE: C"}


def test_pick_area_single_track_pool_does_not_alternate():
    areas = ["CASE: A", "CASE: B"]
    assert topics.pick_area(areas, [{"area": "CASE: A"}]) == "CASE: B"
