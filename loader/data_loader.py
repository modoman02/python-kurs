import os
import glob
import pandas as pd
from typing import Optional

# Mapping of file extensions to pandas loader functions
def load_file(filepath: str) -> pd.DataFrame:
    ext = os.path.splitext(filepath)[1].lower()
    if ext == '.csv':
        return pd.read_csv(filepath)
    elif ext in ('.json',):
        return pd.read_json(filepath)
    elif ext in ('.xlsx', '.xls'):
        return pd.read_excel(filepath)
    else:
        raise ValueError(f"Unsupported file extension: {ext}")


def load_data(path: str = './data', patterns: Optional[list] = None) -> dict:
    """
    Loads datasets from the specified directory.

    path (str): Directory to load from.
    patterns (list): List of file extensions.
                     If None, defaults to common formats.
    return: Dict mapping filename to pandas DataFrame.
    
    raises FileNotFoundError: If directory is empty (after creation) or no matching files found.
    raises ValueError: If a file has an unsupported extension.
    """
    # Default to common dataset patterns
    if patterns is None:
        patterns = ['*.csv', '*.json', '*.xlsx', '*.xls']

    # Ensure directory exists
    if not os.path.isdir(path):
        os.makedirs(path, exist_ok=True)
        raise FileNotFoundError(
            f"Directory '{path}' not found, so it was created. "
            f"Please add your dataset files ({', '.join(patterns)}) and rerun."
        )

    # Collect matching files
    files = []
    for pat in patterns:
        files.extend(glob.glob(os.path.join(path, pat)))

    if not files:
        raise FileNotFoundError(
            f"No files found in '{path}' matching file extensions: {patterns}."
        )

    # Load each file
    data = {}
    for filepath in files:
        filename = os.path.basename(filepath)
        try:
            df = load_file(filepath)
        except Exception as e:
            raise ValueError(f"Failed to load '{filename}': {e}")
        data[filename] = df

    # If only one dataset, return the DataFrame directly
    if len(data) == 1:
        return next(iter(data.values()))

    return data


if __name__ == '__main__':
    try:
        datasets = load_data()
        for name, df in datasets.items():
            print(f"Loaded '{name}' with {len(df)} records.")
    except Exception as e:
        print(e)
        raise