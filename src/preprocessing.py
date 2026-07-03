import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split


def preprocess_data(df):

    # Remove unnecessary columns
    df = df.drop(["EmployeeNumber"], axis=1)

    # Separate target
    y = df["Attrition"]
    X = df.drop("Attrition", axis=1)

    # Convert all categorical columns into numeric columns
    X = pd.get_dummies(X, drop_first=True)

    scaler = StandardScaler()
    X = scaler.fit_transform(X)

    # Convert target to numeric
    y = y.map({"No": 0, "Yes": 1})

    print("\nPreprocessing completed successfully!")
    print("Training features:", X.shape[1])

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test