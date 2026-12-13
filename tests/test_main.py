import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import CANDIDATES, best, score


def test_pool_size():
    assert len(CANDIDATES) == 12


def test_standup_grammar_present():
    for line in CANDIDATES:
        low = line.lower()
        assert "yesterday" in low or "update" in low
        assert "today" in low
        assert "blocker" in low


def test_winner_unique_and_in_pool():
    assert best() in CANDIDATES
    assert CANDIDATES.count(best()) == 1


def test_winner_has_specific_detail():
    assert any(ch.isdigit() for ch in best())


def test_scores_deterministic():
    assert [score(c) for c in CANDIDATES] == [score(c) for c in CANDIDATES]
