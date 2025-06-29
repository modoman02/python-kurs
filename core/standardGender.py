import pandas as pd
import re

# Regular expression that matches "Female" elements
FemRegex = re.compile(r'''(?:\w+[- ]|\w*)? # Stands for extra preffixes or complements e.g. Trans-, cis
                          (?:Fem|Wom|Gir)  # Matches elements containing "fem", "wom", "gir"
                          (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. /femme, (trans), (cis)
                          |\bf\b''',       # Simply looks for f or F
                          re.IGNORECASE | re.VERBOSE) 

# Regular expression that matches "Male" elements
MaleRegex = re.compile(r'''(?:\w+[- ]|\w*)? # Stands for extra preffixes or complements e.g. cis, trans, ostentsibly, kinda
                           (?:Ma|Guy|Boy)   # Matches elements cotaining "ma", "guy", "boy"
                           (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. (CIS), ?, leaning, -ish
                           |\bm\b''',       # Simply looks for m or M
                            re.IGNORECASE | re.VERBOSE)
    
# Load data to standardize
def standardize_gender(df: pd.DataFrame) -> pd.DataFrame:
    df = df

    # Gender-specific data frames creation
    fem_df = df[df['Gender'].str.contains(FemRegex)] # Data frame filtered for group "Female"

    nonFem_df = df[~df['Gender'].str.contains(FemRegex)] # Since words like "female" and "woman" have the words "male" and "man" in them, it is necessary to apply the male regex to a data frame without female gender
    male_df = nonFem_df[nonFem_df['Gender'].str.contains(MaleRegex)] # Data frame filtered for group "Male"

    other_df = nonFem_df[~nonFem_df['Gender'].str.contains(MaleRegex)] # Data frame filtered for group "Other"

    # Arrays with the custom elements inputed by each group
    femaleGroup = fem_df['Gender'].unique()
    maleGroup = male_df['Gender'].unique()
    otherGroup = other_df['Gender'].unique()

    # Application of regex in data, and return of a standard value
    def regex_application(gender: str) -> str:
        gender = gender # The regex already handles the lower/upper case and the extra spaces
        if gender in maleGroup: return "Male"
        elif gender in femaleGroup: return "Female"
        else: return "Other"

    # Application of gender standardization property using regular expressions
    df['Gender'] = df['Gender'].apply(regex_application)

    return df