import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

def perform_logistic_regression(df: pd.DataFrame):
    """
    Performs logistic regression to predict mental health treatment seeking behavior.

    Args:
        df (pd.DataFrame): The cleaned DataFrame.

    Returns:
        None: Prints model performance metrics.
    """
    print("\n--- Logistic Regression Analysis ---")

    # Select features and target variable
    # Target: 'treatment' (Yes/No)
   
    features = [
        'age', 'gender', 'self_employed', 'family_history', 'remote_work',
        'tech_company', 'benefits', 'care_options', 'wellness_program',
        'seek_help', 'anonymity', 'leave', 'mental_health_consequence',
        'phys_health_consequence', 'coworkers', 'supervisor',
        'mental_health_interview', 'phys_health_interview',
        'mental_vs_physical', 'obs_consequence'
    ]
    target = 'treatment'

    df.dropna(subset=[target], inplace=True)

    X = df[features]
    y = df[target]

    for col in X.select_dtypes(include='bool').columns:
        X[col] = X[col].astype(int)

    X = pd.get_dummies(X, drop_first=True)

  
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    model = LogisticRegression(max_iter=1000, solver='liblinear', random_state=42) # Increased max_iter
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))


if __name__ == '__main__':
    import os
    import sys
    sys.path.append(os.path.join(os.path.dirname(__file__), ".", ".")) # Add app directory to path
    from data_loader import load_data, clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    perform_logistic_regression(cleaned_df)
