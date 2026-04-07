"""Visualization functions for job market analysis."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def _prepare_output_dir(output_dir: str | Path) -> Path:
    path = Path(output_dir)
    path.mkdir(parents=True, exist_ok=True)
    return path


def plot_top_skills(top_skills_df: pd.DataFrame, output_dir: str | Path) -> Path:
    """Generate a bar chart with top demanded skills."""
    output_path = _prepare_output_dir(output_dir) / "top_skills_bar.png"

    plt.figure(figsize=(10, 6))
    plt.bar(top_skills_df["skill"], top_skills_df["count"])
    plt.title("Top Skills in Technology Job Listings")
    plt.xlabel("Skill")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(output_path, dpi=140)
    plt.close()

    return output_path


def plot_job_roles_pie(job_titles_df: pd.DataFrame, output_dir: str | Path) -> Path:
    """Generate a pie chart of the most common job roles."""
    output_path = _prepare_output_dir(output_dir) / "job_roles_pie.png"

    plt.figure(figsize=(8, 8))
    plt.pie(
        job_titles_df["count"],
        labels=job_titles_df["job_title"],
        autopct="%1.1f%%",
        startangle=90,
    )
    plt.title("Distribution of Common Job Roles")
    plt.tight_layout()
    plt.savefig(output_path, dpi=140)
    plt.close()

    return output_path


def plot_language_frequency(lang_df: pd.DataFrame, output_dir: str | Path) -> Path:
    """Generate a horizontal bar chart for language frequency."""
    output_path = _prepare_output_dir(output_dir) / "language_frequency.png"

    plt.figure(figsize=(10, 6))
    plt.barh(lang_df["language"], lang_df["count"])
    plt.title("Programming Language Frequency")
    plt.xlabel("Frequency")
    plt.ylabel("Language")
    plt.tight_layout()
    plt.savefig(output_path, dpi=140)
    plt.close()

    return output_path
