import pandas as pd

def load_data(file_path: str = "data/survey.csv") -> pd.DataFrame:
    """
    Loads the Mental Health in Tech Survey dataset from a local CSV file.
    I will have to explain or attach in the ReadME how to load the Data from Kaggle.
    Obviously here key word: Hard Coded

    Args: 
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The loaded dataset. So its ready to go. Obviously this is still locally coded,
        but this we have to fix later.
    """
    print(f"Loading dataset from {file_path}...")
    df = pd.read_csv(file_path)
    print(">>> Dataset loaded successfully")
    return df