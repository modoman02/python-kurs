import os
import glob
import pandas as pd
from typing import List, Union

# Mapping of file extensions to pandas loader functions
def load_file(filepath: str) -> pd.DataFrame:
    ext = os.path.splitext(filepath)[1].lower()
    if ext == '.csv':
        df = pd.read_csv(filepath)
    elif ext == '.json':
        df = pd.read_json(filepath)
    elif ext in ('.xlsx', '.xls'):
        df = pd.read_excel(filepath)
    else:
        raise ValueError(f"Unsupported file extension: {ext}")
    
    print(f'>>> {os.path.basename(filepath)} loaded successfully')
    return df

# Loads datasets from the specified directory
def search_files(filepath: str = './data') -> List[str]:
    # Makes sure directory exists
    if not os.path.isdir(filepath):
        os.makedirs(filepath, exist_ok=True)
        raise FileNotFoundError(
            f"Directory '{filepath}' not found. It is now created."
            "Please add a file and retry."
        )

    # Collect matching files
    patterns = ['*.csv', '*.json', '*.xlsx', '*.xls']
    files = []
    for pat in patterns:
        files.extend(glob.glob(os.path.join(filepath, pat)))
    files = sorted(files)

    if not files:
        raise FileNotFoundError(f"No data files found in '{filepath}'.")
    
    return files

def load_data(path: str = './data', selector: Union[int, str] = 0) -> pd.DataFrame:
    """
    Loads a dataset found by search_file() using load_file() from the specified directory.

    path (str): Directory to load from.
    selector (int | str): If int, picks the file at that index (default: 0).
                          If str, must exactly match one of the filenames
                          (e.g. 'data.csv').

    Raises:
      FileNotFoundError: if the directory is missing or no matching files.
      IndexError: if the integer is out of range.
      ValueError: if the string does not match any file, or if multiple matches.
    """

    files = search_files(path)

    # Select one file
    if isinstance(selector, int):
        try:
            filepath = files[selector]
        except IndexError:
            raise IndexError(
                f"File index {selector} out of range."
                f"Available files (0–{len(files)-1}): {[os.path.basename(f) for f in files]}"
            ) # e.g. "Available files (0–2): ['a.csv', 'b.json', 'z.xlsx']"
    elif isinstance(selector, str):
        # Exact match against basenames
        matches = [f for f in files if os.path.basename(f) == selector]
        # for f in files:
        #     if os.path.basename(f) == selector:
        #         matches.append(f)
        if not matches:
            raise ValueError(
                f"No file named '{selector}' in '{path}'."
                f"Available: {[os.path.basename(f) for f in files]}"
            ) # e.g. "Available: ['a.csv', 'b.json', 'z.xlsx']"
        filepath = matches[0]
    else:
        raise TypeError(f"selector must be int or str, got {type(selector).__name__}")

    # Load & return
    return load_file(filepath)


if __name__ == '__main__':
    try:
        df = load_data()
        files = search_files()
        print(f"\nLoaded {len(df)} records.",
              f"\nAvailable files ({len(files)}): {[os.path.basename(f) for f in files]}")
    except Exception as e:
        print(e)
        raise