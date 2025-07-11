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
        None: Prints the model performance metrics.
    """
    print("\n--- Logistic Regression Analysis ---")

    # Select features and target variable. Features to be defined below.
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

    # Line Drops the Rows where the Target is NAN (Should imo already be handled by data cleaning, but as a safeguard)
    df.dropna(subset=[target], inplace=True)

    # This ensures that categorical features get encoded and that we use dummies for one-hot encoding
    X = df[features].copy()
    y = df[target]
    
    #Converting of dichotom variables to int (0 or 1) for consistency
    bool_cols = X.select_dtypes(include='bool').columns
    # X[bool_cols] = X[bool_cols].astype(int) # Rises a warning: Setting an item of incompatible dtype is deprecated and will raise in a future error of pandas.
    for col in bool_cols: X[col] = X[col].astype(int)  # This replaces the whole series, so pandas gives it the correct dtype

    X = pd.get_dummies(X, drop_first=True)

    #Aligns the columns after the one hot encoding to ensure consistent feature sets
    #This is important if some categories are missing in train / test splits
    # For Simplicity lets assume the categories are present after get_dummies
    # Probably handled differently in real world scenario

    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # Init and train Logistic Regression Model
    model = LogisticRegression(max_iter=1000, solver='liblinear', random_state=42) # Increased max_iter
    model.fit(X_train, y_train)

    # Predictions
    y_pred = model.predict(X_test)

    print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    ## Optional: This calculates the Feature importance (for interpretation)
    # Coefficients of the logistic regression model
    # Note: Interpretation of coefficients for one-hot encoded features can be quiet complex
    # print("\nFeature Coefficients:")
    # feature_coefficients = pd.DataFrame({
    #     \'Feature\': X_train.columns,
    #     \'Coefficient\': model.coef_[0]
    # }).sort_values(by=\'Coefficient\', ascending=False)
    # print(feature_coefficients.head())


if __name__ == '__main__':
    # this would be an example usage (this requires data_loader.py)
    from loader.data_loader import load_data
    from loader.data_cleaner import clean_data

    raw_df = load_data()
    cleaned_df = clean_data(raw_df.copy())

    perform_logistic_regression(cleaned_df)
