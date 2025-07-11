#Main analysis field. I will admit this does not have the most complex statistical analysis but as this is a course in a language im not familiar with i hope this will suffice
#I would sort it in a Bachelor Statistics Course with some basic descriptive statistical analysis. 
import pandas as pd
from scipy.stats import chi2_contingency

def perform_descriptive_analysis(df: pd.DataFrame):
    """
    As mentioned beforhand this Script Performs descriptive statistical analysis on the dataset.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.

    Returns:
        None: Prints descriptive statistics to console.
    """
    print("\n--- Descriptive Statistics ---")
    print("\nAge Distribution:")
    print(df["age"].describe())

    print("\nGender Distribution:")
    print(df["gender"].value_counts(normalize=True))

    print("\nTreatment Seeking Behavior:")
    print(df["treatment"].value_counts(normalize=True))

    print("\nWork Interference due to Mental Health:")
    print(df["work_interfere"].value_counts(normalize=True))

    print("\nCompany Size Distribution:")
    print(df["no_employees"].value_counts(normalize=True))

def perform_chi_squared_test(df: pd.DataFrame, col1: str, col2: str):
    """
    This part aims to perform a Chi-squared test of independence between two categorical variables.

    Args:
        df (pd.DataFrame): The DataFrame.
        col1 (str): Name of the first categorical column.
        col2 (str): Name of the second categorical column.

    Returns:
        None: Prints the Chi-squared test results.
    """
    print(f"\n--- Chi-squared Test: {col1} vs {col2} ---")
    contingency_table = pd.crosstab(df[col1], df[col2])
    chi2, p_value, dof, expected = chi2_contingency(contingency_table)

    print(f"Contingency Table:\n{contingency_table}")
    print(f"Chi-squared Statistic: {chi2:.2f}")
    print(f"P-value: {p_value:.3f}")
    print(f"Degrees of Freedom: {dof}")

    # I aim to give an automated statistical information about the hypothesis test here. I hope this works. 
    if p_value < 0.05: # type: ignore
        print(f"Conclusion: There is a significant association between {col1} and {col2} (p < 0.05).")
    else:
        print(f"Conclusion: There is no significant association between {col1} and {col2} (p >= 0.05).")

if __name__ == "__main__":
        # Example usage (requires data_loader.py)
    import os
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), ".", ".")) # Add app directory to path
    from loading.data_loader import load_data
    from loading.data_cleaner import clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    perform_descriptive_analysis(cleaned_df)

    # Example Chi-squared tests
    perform_chi_squared_test(cleaned_df, "treatment", "family_history")
    perform_chi_squared_test(cleaned_df, "treatment", "gender")
    perform_chi_squared_test(cleaned_df, "work_interfere", "treatment")


