# visualization.py

"""
Visualization module for the Mental Health in Tech Industry Analysis Project.

Generates plots to illustrate relationships and distributions in the dataset.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Optional

# Creates a Categorical Value countplot visualization
def plot_categorical_distribution(
    df: pd.DataFrame,
    var: str,
    palette: str = "viridis",
    filename: Optional[str] = None,
    title: Optional[str] = None,
    xlabel: Optional[str] = None,
    ylabel: str = "Count"
):
    """
    Plots the distribution of a categroical variable in the dataset.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
        var (str): The column name to plot.
        palette (str): The color palette to use (default: "viridis").
        filename (str): File name to save the plot (default: '{var}_distribution.png').
        title (str): Plot title (default: 'Distribution of {var}').
        xlabel (str): Label for x-axis (default: the variable name).
        ylabel (str): Label for y-axis (default: "Count").
    """
    
    var = var.replace(' ', '_').lower()
    plt.figure(figsize=(10, 7))
    sns.countplot(x=var, hue=var, data=df, palette=palette, legend=False)

    pretty_var = var.replace('_', ' ').title()
    plt.title(title or f"Distribution of {pretty_var}")
    plt.xlabel(xlabel or pretty_var)
    plt.ylabel(ylabel)
    
    safe_filename = (filename or f"{var}_distribution").replace(" ", "_").lower()
    plt.tight_layout()
    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{safe_filename}.png")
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
    plt.savefig("results/treatment_vs_family_history.png")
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
    plt.savefig("results/age_distribution.png")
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
    plt.savefig("results/treatment_work_interfere_distribution.png")
    plt.close()

#"link" to main.py
if __name__ == '__main__':
    from loader.data_loader import load_data
    from loader.data_cleaner import clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    plot_categorical_distribution(cleaned_df, 'gender')
    plot_categorical_distribution(cleaned_df, 'work_interfere')
    plot_treatment_vs_family_history(cleaned_df)
    plot_age_distribution(cleaned_df)
    plot_treatment_work_interfere_distribution(cleaned_df)
