import pandas as pd


def load_data():

    file_path = "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"

    df = pd.read_csv(file_path)

    print("=" * 50)
    print("Employee Attrition Dataset Loaded Successfully")
    print("=" * 50)

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    return df