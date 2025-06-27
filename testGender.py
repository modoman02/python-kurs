import pandas as pd
import re


df = pd.read_csv('survey.csv')
survGen = df['Gender'].unique()

# Regular expression that matches  words containing "fem", "wom", "gir" or simply "f"
FemRegex = re.compile(r'''(?:\w+[- ]|\w*)?
                          (?:Fem|Wom|Gir)
                          (?:[- ]\w+|\w*)?
                          |\bf\b''', re.IGNORECASE | re.VERBOSE)

femGen = df[df['Gender'].str.contains(FemRegex)] # Rows containing Female Gender

# Regular expression that matches  words containing "ma", "guy", "boy" or simply "m"
MaleRegex = re.compile(r'''(?:\w+[- ]|\w*)? 
                           (?:Ma|Guy|Boy)
                           (?:[- ]\w+|\w*)?
                           |\bm\b''', re.IGNORECASE | re.VERBOSE)

nonFemGen = df[~df['Gender'].str.contains(FemRegex)]
# Since words like "female" and "woman" have the words "male" and "man" in them, it is necessary to apply the male regex to a data frame without female gender
maleGen = nonFemGen[nonFemGen['Gender'].str.contains(MaleRegex)]

otherGen = nonFemGen[~nonFemGen['Gender'].str.contains(MaleRegex)]