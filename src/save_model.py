import os
import joblib


def save_model(model):

    os.makedirs("models", exist_ok=True)

    joblib.dump(model, "models/employee_attrition_model.pkl")

    print("Model saved successfully!")