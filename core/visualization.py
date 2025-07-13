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

# Creates a categorical value countplot visualization
def plot_categorical_distribution(
    df: pd.DataFrame,
    var: str,
    hue: Optional[str] = None,
    title: Optional[str] = None,
    xlabel: Optional[str] = None,
    ylabel: str = "Count",
    filename: Optional[str] = None,
    palette: str = "viridis"
):
    """
    Plots the distribution of a categroical variable in the dataset.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
        var (str): The column name to plot.
        hue (str): Column name to split bars into other sub-groups (default: "var")
        palette (str): The color palette to use (default: "viridis").
        filename (str): File name to save the plot (default: "{var}_distribution.png").
        title (str): Plot title (default: "Distribution of {var}").
        xlabel (str): Label for x-axis (default: the variable name).
        ylabel (str): Label for y-axis (default: "Count").
    """
    
    # Plot construction
    var = var.replace(' ', '_').lower()
    hue_var = (hue or var).replace(' ', '_').lower() # If hue == None in function args, then hue == var. 
    plt.figure(figsize=(10, 7))
    sns.countplot(x=var, hue=hue_var, data=df, palette=palette)

    # Plot titles
    pretty_var = var.replace('_', ' ').title()
    if hue:
        pretty_hue = hue.replace('_', ' ').title()
        plt.title(title or f"Distribution of {pretty_var} by {pretty_hue} Groups")
    else:
        plt.title(title or f"Distribution of {pretty_var}")
    
    plt.xlabel(xlabel or pretty_var)
    plt.ylabel(ylabel)

    # Plot-file saving
    safe_filename = (filename or f"{var}_distribution").replace(" ", "_").lower()
    if hue: safe_filename += f"_by_{hue}"

    plt.tight_layout()
    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{safe_filename}.png")
    plt.close()

# Creates a relative barplot of boolean values per group
def plot_relative_distribution(
    df: pd.DataFrame,
    bool_grouping: str,
    out_var: str,
    title: Optional[str] = None,
    xlabel: Optional[str] = None,
    ylabel: Optional[str] = None,
    filename: Optional[str] = None,
    palette: str = "magma"
):
    """
    Plots the relation of a boolean variable yes-rate across different groups.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.
        bool_grouping (str): Name of the column to group by (Independant Variable: x).
        out_var (str): Name of the binary outcome column (Dependant Variable: y).
        palette (str): The color palette to use (default: "magma").
        filename (str): File name to save the plot (default: "{out_var}_vs_{bool_grouping}_distribution.png").
        title (str): Plot title (default: "Percentage of {Dep_var} by {Ind_var}").
        xlabel (str): Label for x-axis (default: the grouping variable name).
        ylabel (str): Label for y-axis (default: "Yes-{Outcome_var} Percentage (%)").
    """
    bool_grouping = bool_grouping.replace(' ', '_').lower()
    out_var = out_var.replace(' ', '_').lower()
    # Calculate the positive ("Yes") rate by grouping variable (Group_Yes/Group_Total)
    yes_rate = (
        df[df[out_var] == "Yes"].groupby(bool_grouping).size() 
        / df.groupby(bool_grouping).size()
        ).reset_index(name="group_rate")

    yes_rate["group_rate"] *= 100 # Convert numeric data to percentage

    # Plot construction
    plt.figure(figsize=(10, 7))
    sns.barplot(
        x=bool_grouping,
        y="group_rate",
        hue=bool_grouping,
        data=yes_rate,
        palette=palette,
        legend=False
    )

    # Plot titles
    pretty_x = bool_grouping.replace('_', ' ').title()
    pretty_y = out_var.replace('_', ' ').title()
    plt.title(title or f"Percentage of {pretty_y} by {pretty_x}")
    plt.xlabel(xlabel or pretty_x)
    plt.ylabel(ylabel or f'Yes-{pretty_y} Percentage (%)')

    # Plot-file saving
    safe_filename = (filename or f"{out_var}_vs_{bool_grouping}_distribution").replace(" ", "_").lower()
    plt.tight_layout()
    os.makedirs("results", exist_ok=True)
    plt.savefig(f"results/{safe_filename}.png")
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


if __name__ == '__main__':
    from loader.data_loader import load_data
    from loader.data_cleaner import clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    plot_categorical_distribution(cleaned_df, 'gender')
    plot_categorical_distribution(cleaned_df, 'work_interfere')
    plot_categorical_distribution(cleaned_df, 'work_interfere', 'treatment')
    plot_relative_distribution(cleaned_df, 'family_history', 'treatment')
    plot_relative_distribution(cleaned_df, 'work_interfere', 'treatment')
    plot_age_distribution(cleaned_df)
