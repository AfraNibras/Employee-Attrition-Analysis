import os
import matplotlib.pyplot as plt
import seaborn as sns


def perform_eda(df):

    os.makedirs("images", exist_ok=True)

    sns.set_style("whitegrid")

    # Attrition Distribution
    plt.figure(figsize=(6,4))
    sns.countplot(x="Attrition", data=df)
    plt.title("Employee Attrition Distribution")
    plt.savefig("images/attrition_distribution.png")
    plt.close()

    # Gender vs Attrition
    plt.figure(figsize=(6,4))
    sns.countplot(x="Gender", hue="Attrition", data=df)
    plt.title("Gender vs Attrition")
    plt.savefig("images/gender_vs_attrition.png")
    plt.close()

    # Department vs Attrition
    plt.figure(figsize=(8,5))
    sns.countplot(x="Department", hue="Attrition", data=df)
    plt.title("Department vs Attrition")
    plt.xticks(rotation=15)
    plt.savefig("images/department_vs_attrition.png")
    plt.close()

    # Job Role vs Attrition
    plt.figure(figsize=(12,5))
    sns.countplot(x="JobRole", hue="Attrition", data=df)
    plt.title("Job Role vs Attrition")
    plt.xticks(rotation=45)
    plt.savefig("images/jobrole_vs_attrition.png")
    plt.close()

    print("EDA graphs generated successfully!")