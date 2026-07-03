from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
import pandas as pd
import os


def train_models(X_train, y_train):

    print("\nTraining Logistic Regression Model...")

    logistic_model = LogisticRegression(
        max_iter=2000,
        random_state=42
    )

    logistic_model.fit(X_train, y_train)

    print("✔ Logistic Regression Completed")

    print("\nTraining Random Forest Model...")

    random_forest_model = RandomForestClassifier(
        n_estimators=200,
        random_state=42
    )

    random_forest_model.fit(X_train, y_train)

    print("✔ Random Forest Completed")

    return logistic_model, random_forest_model


def plot_feature_importance(model, feature_names):

    importance = pd.Series(
        model.feature_importances_,
        index=feature_names
    ).sort_values(ascending=False).head(10)

    os.makedirs("images", exist_ok=True)

    plt.figure(figsize=(8,5))
    importance.plot(kind="bar")
    plt.title("Top 10 Important Features")
    plt.tight_layout()
    plt.savefig("images/feature_importance.png")
    plt.close()

    print("Feature importance graph generated successfully!")