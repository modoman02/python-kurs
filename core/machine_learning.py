# machine_learning.py

"""
Machine learning analysis module.

Performs a logistic regression to predict mental health
treatment seeking behavior based on several features.
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Import plotting function
from core.result_visualizations import plot_logistic_regression_coefficients


def perform_logistic_regression(df: pd.DataFrame):
    """
    Perform logistic regression to predict mental health treatment seeking behavior.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.

    Returns:
        None: Prints the model performance metrics.
    """
    print("\n--- Logistic Regression Analysis ---")

    features = [
        'age', 'gender', 'self_employed', 'family_history', 'remote_work',
        'tech_company', 'benefits', 'care_options', 'wellness_program',
        'seek_help', 'anonymity', 'leave', 'mental_health_consequence',
        'phys_health_consequence', 'coworkers', 'supervisor',
        'mental_health_interview', 'phys_health_interview',
        'mental_vs_physical', 'obs_consequence'
    ]
    target = 'treatment'

    # Drop rows where the target is NaN
    df.dropna(subset=[target], inplace=True)

    X = df[features].copy()
    y = df[target]

    # Convert boolean columns to int (0 or 1)
    bool_cols = X.select_dtypes(include='bool').columns
    for col in bool_cols:
        X[col] = X[col].astype(int)

    X = pd.get_dummies(X, drop_first=True)

    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    # Initialize and train Logistic Regression model
    model = LogisticRegression(
        max_iter=1000, solver='liblinear', random_state=42
    )
    model.fit(X_train, y_train)

    # Predictions
    y_pred = model.predict(X_test)

    print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # Plot logistic regression coefficients
    plot_logistic_regression_coefficients(model, X_train.columns)


if __name__ == '__main__':
    from loader.data_loader import load_data
    from loader.data_cleaner import clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    perform_logistic_regression(cleaned_df)