"""Analysis functions for technology job market data."""

from __future__ import annotations

from collections import Counter
from typing import Dict, List, Tuple

import pandas as pd


def extract_skills(df: pd.DataFrame) -> List[str]:
    """Extract and normalize all skills from the required_skills column."""
    all_skills: List[str] = []

    for raw in df["required_skills"].dropna():
        parts = [skill.strip() for skill in str(raw).split(";") if skill.strip()]
        all_skills.extend(parts)

    return all_skills


def top_skills(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Return the top N most demanded skills."""
    skills = extract_skills(df)
    counts = Counter(skills)

    top_items = counts.most_common(top_n)
    return pd.DataFrame(top_items, columns=["skill", "count"])


def top_job_titles(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    """Return the most common job titles."""
    counts = df["job_title"].value_counts().head(top_n).reset_index(name="count")
    counts = counts.rename(columns={"index": "job_title"})
    return counts


def programming_language_frequency(df: pd.DataFrame) -> pd.DataFrame:
    """
    Count frequency of common programming languages in job listings.
    This is a focused view of technologies often relevant for beginners.
    """
    language_aliases: Dict[str, Tuple[str, ...]] = {
        "Python": ("python",),
        "JavaScript": ("javascript",),
        "TypeScript": ("typescript",),
        "Java": ("java",),
        "C#": ("c#", ".net"),
        "Go": ("go",),
        "R": ("r",),
        "Kotlin": ("kotlin",),
        "Dart": ("dart",),
        "SQL": ("sql",),
    }

    # Exact matching prevents false positives (e.g., "r" inside "docker").
    skills = [skill.strip().lower() for skill in extract_skills(df)]
    counts = []

    for language, aliases in language_aliases.items():
        aliases_set = set(aliases)
        count = sum(1 for skill in skills if skill in aliases_set)
        counts.append((language, count))

    lang_df = pd.DataFrame(counts, columns=["language", "count"])
    lang_df = lang_df.sort_values(by="count", ascending=False).reset_index(drop=True)
    return lang_df


def summary_insights(df: pd.DataFrame) -> Dict[str, object]:
    """Create a dictionary with key insights for quick reporting."""
    top_skill_df = top_skills(df, top_n=1)
    top_role_df = top_job_titles(df, top_n=1)
    average_salary = float(df["salary"].dropna().mean()) if "salary" in df else None

    return {
        "total_listings": int(len(df)),
        "top_skill": top_skill_df.iloc[0]["skill"] if not top_skill_df.empty else None,
        "top_skill_count": int(top_skill_df.iloc[0]["count"]) if not top_skill_df.empty else 0,
        "most_common_role": top_role_df.iloc[0]["job_title"] if not top_role_df.empty else None,
        "most_common_role_count": int(top_role_df.iloc[0]["count"]) if not top_role_df.empty else 0,
        "average_salary": round(average_salary, 2) if average_salary is not None else None,
    }
