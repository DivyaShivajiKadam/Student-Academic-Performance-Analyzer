"""
Student Academic Performance Analyzer
Uses NumPy, Pandas, and Matplotlib to analyze student marks from a CSV file.

Run:
    pip install -r requirements.txt
    python main.py
Or:
    python main.py your_file.csv

Expected CSV columns:
    Student_Name, Maths, Science, English
You can add more subject columns. Missing marks are handled automatically.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CSV = BASE_DIR / "students.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_dataset(file_path):
    """Load a CSV and check that it contains student names and marks."""
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        raise FileNotFoundError(f"CSV file not found: {file_path}")
    except Exception as exc:
        raise ValueError(f"Could not read the CSV file: {exc}")

    if "Student_Name" not in df.columns:
        raise ValueError("CSV must contain a 'Student_Name' column.")

    subject_cols = [c for c in df.columns if c != "Student_Name"]
    if not subject_cols:
        raise ValueError("Add at least one subject column containing marks.")

    for col in subject_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df, subject_cols


def calculate_performance(df, subject_cols):
    """Calculate totals, averages, percentages, and grades."""
    result = df.copy()

    # A missing mark is excluded from that student's average.
    result["Total_Marks"] = result[subject_cols].sum(axis=1, min_count=1)
    result["Average"] = result[subject_cols].mean(axis=1)
    result["Percentage"] = result["Average"]  # Assumes each subject is out of 100.

    def assign_grade(value):
        if pd.isna(value):
            return "N/A"
        if value >= 90:
            return "A+"
        if value >= 80:
            return "A"
        if value >= 70:
            return "B"
        if value >= 60:
            return "C"
        if value >= 50:
            return "D"
        if value >= 35:
            return "E"
        return "F"

    result["Grade"] = result["Percentage"].apply(assign_grade)
    return result


def print_insights(df, subject_cols, result):
    """Display missing-value information and useful performance insights."""
    print("\n========== STUDENT PERFORMANCE REPORT ==========")
    print(f"Number of students: {len(df)}")
    print(f"Subjects analyzed: {', '.join(subject_cols)}")

    print("\nMissing values in each column:")
    print(df.isnull().sum().to_string())

    print("\nStudent-wise performance:")
    display_cols = ["Student_Name"] + subject_cols + [
        "Total_Marks", "Average", "Percentage", "Grade"
    ]
    print(result[display_cols].round(2).to_string(index=False))

    print("\nClass insights:")
    print(f"Class average: {result['Average'].mean():.2f}")
    print(f"Highest average: {result['Average'].max():.2f}")
    print(f"Lowest average: {result['Average'].min():.2f}")
    print(f"Students scoring 35% or above: {(result['Percentage'] >= 35).sum()}")
    print(f"Students below 35%: {(result['Percentage'] < 35).sum()}")

    subject_averages = df[subject_cols].mean()
    print("\nAverage marks by subject:")
    print(subject_averages.round(2).to_string())

    if subject_averages.notna().any():
        best_subject = subject_averages.idxmax()
        lowest_subject = subject_averages.idxmin()
        print(f"\nHighest class average subject: {best_subject}")
        print(f"Lowest class average subject: {lowest_subject}")


def create_charts(df, subject_cols, result):
    """Save charts as PNG files in the output folder."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Chart 1: Average marks of each student
    plt.figure(figsize=(10, 5))
    plt.bar(result["Student_Name"], result["Average"])
    plt.title("Average Marks by Student")
    plt.xlabel("Student")
    plt.ylabel("Average Marks (out of 100)")
    plt.xticks(rotation=35, ha="right")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "student_averages.png")
    plt.close()

    # Chart 2: Average marks in each subject
    plt.figure(figsize=(8, 5))
    plt.bar(subject_cols, df[subject_cols].mean())
    plt.title("Subject-wise Class Average")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "subject_averages.png")
    plt.close()

    # Chart 3: Grade distribution
    grade_order = ["A+", "A", "B", "C", "D", "E", "F", "N/A"]
    grade_counts = result["Grade"].value_counts().reindex(grade_order, fill_value=0)
    grade_counts = grade_counts[grade_counts > 0]

    plt.figure(figsize=(7, 5))
    plt.bar(grade_counts.index, grade_counts.values)
    plt.title("Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "grade_distribution.png")
    plt.close()

    print(f"\nCharts saved in: {OUTPUT_DIR}")


def main():
    file_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CSV

    try:
        df, subject_cols = load_dataset(file_path)

        # NumPy is used for numerical summary calculations.
        marks_array = df[subject_cols].to_numpy(dtype=float)
        valid_marks = marks_array[~np.isnan(marks_array)]
        if valid_marks.size and ((valid_marks < 0).any() or (valid_marks > 100).any()):
            print("Warning: Some marks are outside the expected 0–100 range.")

        result = calculate_performance(df, subject_cols)
        print_insights(df, subject_cols, result)
        create_charts(df, subject_cols, result)

        OUTPUT_DIR.mkdir(exist_ok=True)
        result.to_csv(OUTPUT_DIR / "performance_report.csv", index=False)
        print(f"Detailed report saved to: {OUTPUT_DIR / 'performance_report.csv'}")

    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
        print("Check the CSV file and try again.")


if __name__ == "__main__":
    main()
