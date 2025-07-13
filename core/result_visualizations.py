# core/result_visualizations.py

import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def plot_logistic_regression_coefficients(model, feature_names) -> None:
    """
    Plot coefficients from a trained logistic regression model.

    This plot shows how each feature increases or decreases
    the likelihood of seeking mental health treatment.

    Args:
        model: Fitted logistic regression model.
        feature_names (list or Index): Names of the model's features.
    """
    coefficients = model.coef_[0]
    coef_df = pd.DataFrame({
        'Feature': feature_names,
        'Coefficient': coefficients
    }).sort_values(by='Coefficient', ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(
        data=coef_df,
        x='Coefficient',
        y='Feature',
        hue='Feature',
        palette='coolwarm'
    )
    plt.title(
        "Logistic Regression Coefficients:\n"
        "Impact on Probability of Seeking Mental Health Treatment"
    )
    plt.tight_layout()

    os.makedirs("results", exist_ok=True)
    plt.savefig("results/logistic_regression_coefficients.png")
    plt.close()