from data_loader import load_data
import pandas as pd
import re


df = load_data()
survGen = df['Gender'].unique()

# Regular expression that matches "Female" elements
FemRegex = re.compile(r'''(?:\w+[- ]|\w*)? # Stands for extra preffixes or complements e.g. Trans-, cis
                          (?:Fem|Wom|Gir)  # Matches elements containing "fem", "wom", "gir"
                          (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. /femme, (trans), (cis)
                          |\bf\b''', re.IGNORECASE | re.VERBOSE) # Simply looks for f or F

# Regular expression that matches  "Male" elements
MaleRegex = re.compile(r'''(?:\w+[- ]|\w*)? # Stands for extra preffixes or complements e.g. cis, trans, ostentsibly, kinda
                           (?:Ma|Guy|Boy)   # Matches elements cotaining "ma", "guy", "boy"
                           (?:[- ]\w+|\w*)? # Stands for extra suffixes or complements e.g. (CIS), ?, leaning, -ish
                           |\bm\b''', re.IGNORECASE | re.VERBOSE) # Simply looks for m or M

fem_df = df[df['Gender'].str.contains(FemRegex)] # Rows containing Female Gender

# Since words like "female" and "woman" have the words "male" and "man" in them, it is necessary to apply the male regex to a data frame without female gender
nonFem_df = df[~df['Gender'].str.contains(FemRegex)]
male_df = nonFem_df[nonFem_df['Gender'].str.contains(MaleRegex)]

other_df = nonFem_df[~nonFem_df['Gender'].str.contains(MaleRegex)]

# Arrays with words assigned to each group
femaleGroup = fem_df['Gender'].unique()
maleGroup = male_df['Gender'].unique()
otherGroup = other_df['Gender'].unique()

# Function of standardization
def standardize_gender(gender):
    gender = str(gender) # The regex already handles the lower/upper case and the extra spaces
    if gender in maleGroup: return "Male"
    elif gender in femaleGroup: return "Female"
    else: "Other"





