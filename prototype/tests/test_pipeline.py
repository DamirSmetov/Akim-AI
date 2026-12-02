# SPDX-License-Identifier: Apache-2.0
import pandas as pd

from pipeline import load_bronze, prioritise, to_silver


def _bronze():
    base = {"district": "Алмалинский", "lat": 43.25, "lon": 76.91, "source": "Threads",
            "created": "2026-11-02T10:00:00", "label": None}
    return pd.DataFrame([
        {**base, "text": "Огромная яма на дороге возле школы", "author_id": "u1"},
        {**base, "text": "Огромная яма на дороге возле школы", "author_id": "u1"},   # duplicate
        {**base, "text": "  Огромная   яма на дороге возле школы ", "author_id": "u2"},  # same text, other author
        {**base, "text": "!!!", "author_id": "u3"},                                   # junk
    ])


def test_silver_drops_junk_and_duplicates():
    silver = to_silver(_bronze())
    assert len(silver) == 2
    assert set(silver["author_id"]) == {"u1", "u2"}


def test_silver_normalises_whitespace_and_dates():
    silver = to_silver(_bronze())
    assert "  " not in " ".join(silver["text"])
    assert str(silver["created"].dtype).startswith("datetime64")


def test_prioritise_counts_independent_authors_and_sorts():
    gold = to_silver(_bronze()).assign(category="Дороги")
    result = prioritise(gold)
    assert result.loc[0, "independent_reports"] == 2
    assert result["priority_score"].is_monotonic_decreasing


def test_real_bronze_file_loads():
    bronze = load_bronze()
    assert len(bronze) > 100
    assert len(to_silver(bronze)) < len(bronze)
