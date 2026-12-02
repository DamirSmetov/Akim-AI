# SPDX-License-Identifier: Apache-2.0
"""Data layer of the Medallion architecture.

Bronze (raw JSONL)  ->  Silver (cleaned, de-duplicated)  ->  priority ranking of Gold data.

Interface contract used by the rest of the team:
    load_bronze(path=BRONZE) -> DataFrame
    to_silver(bronze)        -> DataFrame  [text, district, lat, lon, source, author_id, created, label]
    prioritise(gold)         -> DataFrame  (gold must contain a ``category`` column)
"""
import re
from pathlib import Path

import pandas as pd

BRONZE = Path(__file__).parent / "data" / "bronze" / "raw_reports.jsonl"
MIN_LETTERS = 10  # reports with fewer letters are treated as junk


def load_bronze(path=BRONZE) -> pd.DataFrame:
    """Read raw, unmodified reports."""
    return pd.read_json(path, lines=True)


def to_silver(bronze: pd.DataFrame) -> pd.DataFrame:
    """Clean text, drop junk, remove duplicates (same text + same author)."""
    df = bronze.copy()
    df["text"] = df["text"].astype(str).str.strip().str.replace(r"\s+", " ", regex=True)
    df = df[df["text"].apply(lambda t: len(re.findall(r"[А-Яа-яA-Za-z]", t)) >= MIN_LETTERS)]
    df = df.drop_duplicates(subset=["text", "author_id"]).reset_index(drop=True)
    df["created"] = pd.to_datetime(df["created"])
    return df


def prioritise(gold: pd.DataFrame) -> pd.DataFrame:
    """Rank problems by INDEPENDENT evidence: unique authors and distinct sources per category+district."""
    grouped = gold.groupby(["category", "district"]).agg(
        reports=("text", "count"),
        independent_reports=("author_id", "nunique"),
        sources=("source", "nunique"),
    ).reset_index()
    grouped["priority_score"] = grouped["independent_reports"] * 2 + grouped["sources"]
    return grouped.sort_values("priority_score", ascending=False).reset_index(drop=True)
