from loader.standardGender import standardize_gender
from loader.data_loader import load_data
import pandas as pd

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans the raw mental health survey data.
    - Renames columns for consistency.
    - Handles missing values.
    - Standardizes categorical variables.
    - Converts age to a reasonable range.

    Args:
        df (pd.DataFrame): The raw DataFrame.

    Returns:
        pd.DataFrame: The cleaned DataFrame.
    """
    # Rename columns for easier access
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    # Handle 'Age' column
    df["age"] = pd.to_numeric(df["age"], errors="coerce") # Convert to numeric, coerce errors to NaN.
    df = df[(df["age"] >= 18) & (df["age"] <= 100)] # Filter out all Ages below 18 and above 100.
    df["age"].fillna(df["age"].median(), inplace=True) # Fill NaN value with median (This imputation has huge statistical implications which are not always recommended).
    df["age"] = df["age"].astype(int)

    # Normalize diverse gender expressions into three main categories 
    df = standardize_gender(df)
    print(f"Unique standardized genders: {df['gender'].unique()}")

    # Fill missing values for 'work_interfere' with 'Don\'t know'
    df["work_interfere"].fillna("Don\'t know", inplace=True)

    # Convert 'self_employed' and 'remote_work' to boolean /dichotom where applicable
    df["self_employed"] = df["self_employed"].map({'Yes': True, 'No': False})
    df["remote_work"] = df["remote_work"].map({'Yes': True, 'No': False})

    # Drop 'comments' column
    if "comments" in df.columns:
        df.drop("comments", axis=1, inplace=True)

    # Final cleaned DataFrame
    return df

if __name__ == '__main__':
    from loader.data_loader import load_data
    
    # Example usage:
    raw_df = load_data()
    print("\nRaw Data Head:")
    print(raw_df.head())

    cleaned_df = clean_data(raw_df.copy())
    print("\nCleaned Data Head:")
    print(cleaned_df.head())
    print("\nCleaned Data Info:")
    cleaned_df.info()
    print("\nUnique Genders:", cleaned_df["gender"].unique())
    print("\nAge Distribution:\n", cleaned_df["age"].describe())