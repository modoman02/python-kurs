from standardGender import standardize_gender
import pandas as pd
import os

def load_data(file_path: str = "data/survey.csv") -> pd.DataFrame:
    """
    Loads the Mental Health in Tech Survey dataset from a local CSV file.
    I will have to explain or attach in the ReadME how to load the Data from Keggle.
    Obviously here key word: Hard Coded

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The loaded dataset. So its ready to go. Obviously this is still locally coded,
        but this we have to fix later.
    """
    print(f"Loading dataset from {file_path}...")
    df = pd.read_csv(file_path)
    print("Dataset loaded successfully.")
    return df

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
    # Convert to numeric, coerce errors to NaN, then fill NaN with median --> This imputation has huge conceptual implications which are not recommended. We have to talk about this.
    df["age"] = pd.to_numeric(df["age"], errors="coerce")
    df = df[(df["age"] >= 18) & (df["age"] <= 100)] # Filter out all Ages below 18 and above 100. This we have to explain. I need to find a study for this scientific practice. 
    df["age"].fillna(df["age"].median(), inplace=True)
    df["age"] = df["age"].astype(int)

    # Normalize diverse gender expressions into three main categories 
    #def standardize_gender(gender):
    #    gender = str(gender).lower().strip()
    #    if "male" in gender or gender == "m" or gender == "cis male" or gender == "male (cis)" or gender == "male-ish" or gender == "maile" or gender == "msle" or gender == "malr" or gender == "make":
    #        return "Male"
    #    elif "female" in gender or gender == "f" or gender == "cis female" or gender == "female (cis)" or gender == "woman" or gender == "fem":
    #        return "Female"
    #    else:
    #        return "Other"
    #df["gender"] = df["gender"].apply(standardize_gender)
    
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


