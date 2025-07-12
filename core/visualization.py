# visualization.py

"""
Visualization module for the Mental Health in Tech Industry Analysis Project.

Generates plots to illustrate relationships and distributions in the dataset.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Function to Visualize the Gender Distribution
def plot_gender_distribution(df: pd.DataFrame):
    """
    Plots the distribution of gender in the dataset.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(8, 6))
    sns.countplot(x="gender", hue="gender", data=df, palette="viridis", legend=False)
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
    # Calculate treatment rate per family history group (TreatmentSearch/Total)
    treatment_rate = (
        df[df["treatment"] == "Yes"].groupby("family_history").size() 
        / df.groupby("family_history").size()
        ).reset_index(name="treatment_rate")

    # Convert numeric data to percentage
    treatment_rate["treatment_rate"] *= 100

    # Plot
    plt.figure(figsize=(8, 6))
    sns.barplot(
        x="family_history",
        y="treatment_rate",
        hue="family_history",
        data=treatment_rate,
        palette="magma",
        legend=False
    )    
    plt.title("Percentage of People Seeking Treatment by Family History")
    plt.xlabel("Family History of Mental Illness")
    plt.ylabel("Percentage Seeking Treatment (%)")
    plt.ylim(0, 100)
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
    sns.countplot(x="work_interfere", hue="work_interfere", data=df, palette="cividis", legend=False)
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
    sns.histplot(df, x="age", hue="gender", bins=20, kde=True, palette="plasma")
    plt.title("Age Distribution of Respondents")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("plots/age_distribution.png")
    plt.close()

def plot_treatment_family_history_distribution(df: pd.DataFrame):
    """
    Plots the distribution of treatment seeking behavior based on family history.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(10, 7))
    sns.countplot(x="family_history", hue="treatment", data=df, palette="viridis")
    plt.title("Treatment Seeking Behavior by Family History")
    plt.xlabel("Family History of Mental Illness")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("plots/treatment_family_history_distribution.png")
    plt.close()

def plot_treatment_work_interfere_distribution(df: pd.DataFrame):
    """
    Plots the distribution of treatment seeking behavior based on work interference.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
    """
    plt.figure(figsize=(10, 7))
    sns.countplot(x="work_interfere", hue="treatment", data=df, palette="magma")
    plt.title("Treatment Seeking Behavior by Work Interference")
    plt.xlabel("Work Interference")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("plots/treatment_work_interfere_distribution.png")
    plt.close()

#"link" to main.py
if __name__ == '__main__':
    from loader.data_loader import load_data
    from loader.data_cleaner import clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    plot_gender_distribution(cleaned_df)
    plot_treatment_vs_family_history(cleaned_df)
    plot_work_interfere_distribution(cleaned_df)
    plot_age_distribution(cleaned_df)
    plot_treatment_family_history_distribution(cleaned_df)
    plot_treatment_work_interfere_distribution(cleaned_df)
