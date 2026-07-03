from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)


def evaluate_model(model, X_test, y_test, model_name):

    predictions = model.predict(X_test)

    print("\n" + "=" * 50)
    print(f"{model_name} Evaluation")
    print("=" * 50)

    print("Accuracy :", round(accuracy_score(y_test, predictions), 4))
    print("Precision:", round(precision_score(y_test, predictions), 4))
    print("Recall   :", round(recall_score(y_test, predictions), 4))
    print("F1 Score :", round(f1_score(y_test, predictions), 4))
    print("ROC-AUC  :", round(roc_auc_score(y_test, predictions), 4))

    print("\nConfusion Matrix")
    print(confusion_matrix(y_test, predictions))

    print("\nClassification Report")
    print(classification_report(y_test, predictions))