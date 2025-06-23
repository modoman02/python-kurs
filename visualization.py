# Adding all Libaries
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

# Function to Visualize the Gender Distribution

def plot_gender_distribution(df: pd.DataFrame):
    """
    Plots the distribution of gender in the dataset.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(8, 6))
    sns.countplot(x="gender", data=df, palette="viridis")
    plt.title("Distribution of Gender")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.tight_layout()
    os.makedirs("plots", exist_ok=True)
    plt.savefig("plots/gender_distribution.png")
    plt.close()

# Function to visualize Treatment vs Family History
def plot_treatment_vs_family_history(df: pd.DataFrame):
    """
    Plots the relationship between seeking treatment and family history of mental illness.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(10, 7))
    sns.countplot(x="family_history", hue="treatment", data=df, palette="magma")
    plt.title("Treatment Seeking Behavior vs. Family History of Mental Illness")
    plt.xlabel("Family History of Mental Illness")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("plots/treatment_vs_family_history.png")
    plt.close()

#Function to visualize Work Interfere Distribution
def plot_work_interfere_distribution(df: pd.DataFrame):
    """
    Plots the distribution of how mental health interferes with work.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(10, 7))
    sns.countplot(x="work_interfere", data=df, palette="cividis")
    plt.title("How Mental Health Interferes with Work")
    plt.xlabel("Work Interference")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("plots/work_interfere_distribution.png")
    plt.close()

#Function to visualize Age Distribution

def plot_age_distribution(df: pd.DataFrame):
    """
    Plots the distribution of age.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(10, 7))
    sns.histplot(df["age"], bins=20, kde=True, palette="plasma")
    plt.title("Age Distribution of Respondents")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("plots/age_distribution.png")
    plt.close()

#"link" to main.py
if __name__ == '__main__':
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), ".", ".")) # Add app directory to path
    from data_loader import load_data, clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    plot_gender_distribution(cleaned_df)
    plot_treatment_vs_family_history(cleaned_df)
    plot_work_interfere_distribution(cleaned_df)
    plot_age_distribution(cleaned_df)


