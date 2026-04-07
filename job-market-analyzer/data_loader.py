"""Module responsible for loading and preparing job listing data."""

from __future__ import annotations

from pathlib import Path
from typing import List

import pandas as pd


EXPECTED_COLUMNS: List[str] = [
    "job_title",
    "required_skills",
    "company",
    "location",
    "salary",
]


def load_data(csv_path: str | Path) -> pd.DataFrame:
    """Load the CSV file into a DataFrame and validate expected columns."""
    csv_path = Path(csv_path)

    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found at: {csv_path}")

    df = pd.read_csv(csv_path)
    missing_columns = [col for col in EXPECTED_COLUMNS if col not in df.columns]

    if missing_columns:
        raise ValueError(
            "The dataset is missing required columns: "
            + ", ".join(missing_columns)
        )

    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Basic data cleaning:
    - remove duplicated rows
    - trim text fields
    - normalize 'required_skills' separators
    - ensure salary is numeric when available
    """
    cleaned = df.copy()
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    text_columns = ["job_title", "required_skills", "company", "location"]
    for column in text_columns:
        cleaned[column] = cleaned[column].astype(str).str.strip()

    # Normalize separators to semicolon and remove duplicated spaces.
    cleaned["required_skills"] = (
        cleaned["required_skills"]
        .str.replace(",", ";", regex=False)
        .str.replace(" / ", ";", regex=False)
        .str.replace("|", ";", regex=False)
    )

    # Coerce salary to numeric; invalid values become NaN.
    cleaned["salary"] = pd.to_numeric(cleaned["salary"], errors="coerce")

    return cleaned
