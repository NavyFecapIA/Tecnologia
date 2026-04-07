"""Entry point for the job market analyzer project."""

from __future__ import annotations

from pathlib import Path

from analysis import (
    programming_language_frequency,
    summary_insights,
    top_job_titles,
    top_skills,
)
from data_loader import clean_data, load_data
from visualization import plot_job_roles_pie, plot_language_frequency, plot_top_skills


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    data_path = base_dir / "data" / "tech_jobs_sample.csv"
    output_dir = base_dir / "outputs"

    print("Loading dataset...")
    df = load_data(data_path)

    print("Cleaning dataset...")
    clean_df = clean_data(df)

    print("Running analysis...")
    top_skills_df = top_skills(clean_df, top_n=10)
    top_roles_df = top_job_titles(clean_df, top_n=8)
    language_df = programming_language_frequency(clean_df)
    insights = summary_insights(clean_df)

    print("\nTop 10 most demanded skills:")
    print(top_skills_df.to_string(index=False))

    print("\nMost common job titles:")
    print(top_roles_df.to_string(index=False))

    print("\nProgramming language frequency:")
    print(language_df.to_string(index=False))

    print("\nKey insights:")
    print(f"- Total listings analyzed: {insights['total_listings']}")
    print(
        f"- Most demanded skill: {insights['top_skill']} "
        f"({insights['top_skill_count']} mentions)"
    )
    print(
        f"- Most common role: {insights['most_common_role']} "
        f"({insights['most_common_role_count']} listings)"
    )
    if insights["average_salary"] is not None:
        print(f"- Average salary (sample): R$ {insights['average_salary']:.2f}")

    print("\nGenerating charts...")
    skills_chart = plot_top_skills(top_skills_df, output_dir)
    roles_chart = plot_job_roles_pie(top_roles_df, output_dir)
    lang_chart = plot_language_frequency(language_df, output_dir)

    print("Charts saved:")
    print(f"- {skills_chart}")
    print(f"- {roles_chart}")
    print(f"- {lang_chart}")

    print("\nDone. Project analysis completed successfully.")


if __name__ == "__main__":
    main()
