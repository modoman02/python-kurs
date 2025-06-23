import pandas as pd
from data_loader import load_data

df = load_data()  # <-- here once again this is not a good way of defining it. its hard coded. We have to change that for the final review. 
df.columns = df.columns.str.strip().str.lower()

standardized_gender = df["gender"].str.lower().str.strip().replace({
    "male": "Male",
    "m": "Male",
    "cis male": "Male",
    "cis man": "Male",
    "man": "Male",
    "malr": "Male",
    "make": "Male",
    "msle": "Male",
    "maile": "Male",
    "mal": "Male",
    "male-ish": "Male",
    "mail": "Male",
    "female": "Female",
    "f": "Female",
    "cis female": "Female",
    "cis-female/femme": "Female",
    "woman": "Female",
    "femail": "Female",
    "femake": "Female",
    "female (cis)": "Female",
    "female (trans)": "Female",
    "trans-female": "Female",
    "trans woman": "Female",
    "non-binary": "Other",
    "genderqueer": "Other",
    "androgyne": "Other",
    "agender": "Other",
    "enby": "Other",
    "fluid": "Other",
    "queer": "Other",
    "queer/she/they": "Other",
    "nah": "Other",
    "all": "Other",
    "something kinda male?": "Other",
    "ostensibly male, unsure what that really means": "Other",
    "a little about you": "Other",
    "guy (-ish) ^_^": "Other",
    "p": "Other"
    # well this is one attempt. It yielded better results. Still im not a fan of this manual approach. Its too prone for mistakes and there must be an automated gender social science item template
    # which has at least some sort of parallel validity. 
})

print("\n--- Standardized Gender Counts ---")
print(standardized_gender.value_counts())