from src.dashboard import create_dashboard
from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import perform_eda
from src.model import train_models
from src.evaluation import evaluate_model
from src.save_model import save_model


def main():

    print("\nStarting Employee Attrition Analysis Project...\n")

    # Load Dataset
    df = load_data()

    # Exploratory Data Analysis
    perform_eda(df)

    # HR Dashboard
    create_dashboard(df)

    # Data Preprocessing
    X_train, X_test, y_train, y_test = preprocess_data(df)

    # Train Models
    logistic_model, random_forest_model = train_models(
        X_train,
        y_train
    )

    # Evaluate Models
    evaluate_model(
        logistic_model,
        X_test,
        y_test,
        "Logistic Regression"
    )

    evaluate_model(
        random_forest_model,
        X_test,
        y_test,
        "Random Forest"
    )

    # Save Best Model (Logistic Regression)
    save_model(logistic_model)

    print("\nProject Completed Successfully!")


if __name__ == "__main__":
    main()