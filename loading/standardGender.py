from typing import List, Tuple
import pandas as pd
import re

# Regular expression that matches "Female" elements
FemRegex = re.compile(r'''(?:\w+[- ]|\w*.*)? # Stands for extra prefixes or complements e.g. Trans-, cis
                        (?:Fem|Wom|Gir)  # Matches elements containing "fem", "wom", "gir"
                        (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. /femme, (trans), (cis)
                        |\bf\b''',       # Simply looks for f or F
                        re.IGNORECASE | re.VERBOSE) 

# Regular expression that matches "Male" elements
MaleRegex = re.compile(rf'''^(?!{FemRegex.pattern}) # Since words like "female" and "woman" contain "male" and "man", it is necessary to remove female expressions first
                        (?:\w+[- ]|\w*.*)? # Stands for extra prefixes or complements e.g. cis, trans, ostensibly, kinda
                        (?:Ma|Guy|Boy)   # Matches elements containing "ma", "guy", "boy"
                        (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. (CIS), ?, leaning, -ish
                        |\bm\b''',       # Simply looks for m or M
                            re.IGNORECASE | re.VERBOSE)

# Groups the gender values into standardized groups based on the set regex
def gender_grouping(df: pd.DataFrame) -> Tuple[List[pd.Series], List[str]]:
    # Boolean data frames creation for gender grouping
    is_fem = df['gender'].str.contains(FemRegex, na=False) # Boolean df for female expressions

    is_male = df['gender'].str.contains(MaleRegex, na=False) # Boolean df for male expressions

    is_other = ~is_fem & ~is_male # Boolean df for other gender expressions

    # List containing the classified custom elements inputted in each group
    femaleGroup = df['gender'][is_fem].unique().tolist()
    maleGroup = df['gender'][is_male].unique().tolist()
    otherGroup = df['gender'][is_other].unique().tolist()

    return [is_fem, is_male, is_other], [femaleGroup, maleGroup, otherGroup]

# Application of regex in data and return of df with gender standard values
def standardize_gender(df: pd.DataFrame) -> pd.DataFrame:
    [is_fem, is_male, is_other], _ = gender_grouping(df)

    # Change of data values to a standardized element
    df.loc[is_fem, 'gender'] = 'Female'
    df.loc[is_male, 'gender'] = 'Male'
    df.loc[is_other, 'gender'] = 'Other'

    return df

if __name__ == '__main__':
    from loading.data_loader import load_data

    raw_df = load_data()
    raw_df.columns = raw_df.columns.str.lower()

    _, genderElements = gender_grouping(raw_df)
    print("\nElements in \"Female\" group:")
    print(genderElements[0])
    print("\nElements in \"Male\" group:")
    print(genderElements[1])
    print("\nElements in \"Other\" group:")
    print(genderElements[2])

    standardize_gender(raw_df)
    print("\n--- Changed genders to a standard value: ---")
    print(raw_df.head())