import pandas as pd
import re

# Regular expression that matches "Female" elements
FemRegex = re.compile(r'''(?:\w+[- ]|\w*)? # Stands for extra prefixes or complements e.g. Trans-, cis
                          (?:Fem|Wom|Gir)  # Matches elements containing "fem", "wom", "gir"
                          (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. /femme, (trans), (cis)
                          |\bf\b''',       # Simply looks for f or F
                          re.IGNORECASE | re.VERBOSE) 

# Regular expression that matches "Male" elements
MaleRegex = re.compile(r'''(?:\w+[- ]|\w*)? # Stands for extra prefixes or complements e.g. cis, trans, ostentsibly, kinda
                           (?:Ma|Guy|Boy)   # Matches elements containing "ma", "guy", "boy"
                           (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. (CIS), ?, leaning, -ish
                           |\bm\b''',       # Simply looks for m or M
                            re.IGNORECASE | re.VERBOSE)
    
# Load data to standardize
def standardize_gender(df: pd.DataFrame) -> pd.DataFrame:
    df = df

    # Gender-specific data frames creation
    fem_df = df[df['gender'].str.contains(FemRegex)] # Data frame filtered for group "Female"

    nonFem_df = df[~df['gender'].str.contains(FemRegex)] # Since words like "female" and "woman" have the words "male" and "man" in them, it is necessary to apply the male regex to a data frame without female gender
    male_df = nonFem_df[nonFem_df['gender'].str.contains(MaleRegex)] # Data frame filtered for group "Male"

    other_df = nonFem_df[~nonFem_df['gender'].str.contains(MaleRegex)] # Data frame filtered for group "Other"

    # Arrays with the custom elements inputted by each group
    femaleGroup = fem_df['gender'].unique()
    maleGroup = male_df['gender'].unique()
    otherGroup = other_df['gender'].unique()

    # Application of regex in data, and return of a standard value
    def regex_application(gender: str) -> str:
        gender = gender # The regex already handles the lower/upper case and the extra spaces
        if gender in maleGroup: return "Male"
        elif gender in femaleGroup: return "Female"
        else: return "Other"

    # Application of gender standardization property using regular expressions
    df['gender'] = df['gender'].apply(regex_application)

    return df

if __name__ == '__main__':
    from preprocessing.data_loader import load_data