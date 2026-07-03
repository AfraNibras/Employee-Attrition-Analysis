import os
import matplotlib.pyplot as plt


def create_dashboard(df):

    os.makedirs("images", exist_ok=True)

    # KPIs
    total_employees = len(df)
    employees_left = (df["Attrition"] == "Yes").sum()
    attrition_rate = (employees_left / total_employees) * 100
    avg_income = df["MonthlyIncome"].mean()

    # Create Dashboard
    fig = plt.figure(figsize=(16, 10))

    # Dashboard Title
    fig.suptitle(
        "HR Analytics Dashboard",
        fontsize=20,
        fontweight="bold"
    )

    # KPI Text
    plt.figtext(
        0.05,
        0.92,
        f"Total Employees\n{total_employees}",
        fontsize=12,
        bbox=dict(facecolor="lightblue")
    )

    plt.figtext(
        0.28,
        0.92,
        f"Employees Left\n{employees_left}",
        fontsize=12,
        bbox=dict(facecolor="lightcoral")
    )

    plt.figtext(
        0.52,
        0.92,
        f"Attrition Rate\n{attrition_rate:.2f}%",
        fontsize=12,
        bbox=dict(facecolor="khaki")
    )

    plt.figtext(
        0.76,
        0.92,
        f"Average Monthly Income\n₹{avg_income:.0f}",
        fontsize=12,
        bbox=dict(facecolor="lightgreen")
    )

    # Department Distribution
    plt.subplot(2, 2, 1)
    df["Department"].value_counts().plot(kind="bar")
    plt.title("Employees by Department")
    plt.xticks(rotation=20)

    # Gender Distribution
    plt.subplot(2, 2, 2)
    df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.ylabel("")
    plt.title("Gender Distribution")

    # Attrition
    plt.subplot(2, 2, 3)
    df["Attrition"].value_counts().plot(kind="bar")
    plt.title("Employee Attrition")

    # Overtime vs Attrition
    plt.subplot(2, 2, 4)
    overtime = (
        df.groupby("OverTime")["Attrition"]
        .value_counts()
        .unstack()
    )
    overtime.plot(kind="bar", ax=plt.gca())
    plt.title("OverTime vs Attrition")
    plt.xticks(rotation=0)

    plt.tight_layout(rect=[0, 0, 1, 0.88])

    plt.savefig("images/hr_dashboard.png")

    plt.close()

    print("HR Dashboard created successfully!")