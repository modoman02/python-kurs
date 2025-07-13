# main.py

"""
Main execution script for the Mental Health in Tech Industry Analysis Project.

This script:
- Loads and cleans the dataset
- Performs descriptive analyses and statistical tests
- Runs a logistic regression model
- Generates and saves visualizations
"""

# Libraries
import os
import sys

# Add the app directory to the Python path
# Note: This hardcoded path may require adjustment in other environments
sys.path.append(os.path.join(os.path.dirname(__file__), "app"))

from loader.data_loader import load_data
from loader.data_cleaner import clean_data
from core.analysis import perform_descriptive_analysis, perform_chi_squared_test
from core.machine_learning import perform_logistic_regression
from core.visualization import (
    plot_categorical_distribution,
    plot_relative_distribution,
    plot_age_distribution
)


def main():
    print("Starting Mental Health in Tech Industry Analysis Project...")

    # 1. Load and Clean Data
    print("\nLoading and cleaning data...")
    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())
    print("Data loading and cleaning complete.")

    # 2. Perform the Basic Descriptive Analysis and Statistical Tests
    print("\nPerforming descriptive analysis and statistical tests...")
    perform_descriptive_analysis(cleaned_df)

    # Example Chi-squared tests
    perform_chi_squared_test(cleaned_df, "treatment", "family_history")
    perform_chi_squared_test(cleaned_df, "treatment", "gender")
    perform_chi_squared_test(cleaned_df, "work_interfere", "treatment")
    print("Descriptive analysis and statistical tests complete.")

    # 3. Perform Machine Learning Analysis (Logistic Regression)
    print("\nPerforming machine learning analysis (Logistic Regression)...")
    perform_logistic_regression(cleaned_df.copy())
    print("Machine learning analysis complete.")

    # 4. Generate Visualizations
    print("\nGenerating visualizations...")
    os.makedirs("results", exist_ok=True)
    plot_categorical_distribution(cleaned_df, 'gender')
    plot_categorical_distribution(cleaned_df, 'work_interfere')
    plot_categorical_distribution(cleaned_df, 'work_interfere', 'treatment')
    plot_relative_distribution(cleaned_df, 'family_history', 'treatment')
    plot_relative_distribution(cleaned_df, 'work_interfere', 'treatment')
    plot_age_distribution(cleaned_df)
    print("Visualizations generated and saved in the 'results/' directory.")

    print("\nMental Health in Tech Industry Analysis Project Finished.")


if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)

    class Tee:
        """
        Redirects all console output to both terminal and a file.
        """
        def __init__(self, filename):
            self.file = open(filename, "w", encoding="utf-8")
            self.stdout = sys.stdout

        def write(self, data):
            self.file.write(data)
            self.stdout.write(data)

        def flush(self):
            self.file.flush()
            self.stdout.flush()

        def close(self):
            self.file.close()
            sys.stdout = self.stdout

    tee = Tee("results/analysis_results.txt")
    sys.stdout = tee

    try: main()
    finally: tee.close()