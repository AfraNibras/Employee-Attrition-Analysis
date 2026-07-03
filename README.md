# Employee Attrition Analysis

## Project Overview

This project predicts whether an employee is likely to leave the company (Attrition) using Machine Learning techniques.

The project includes data preprocessing, exploratory data analysis (EDA), an HR Analytics Dashboard with KPIs, machine learning model training, model evaluation, model saving, and business insights.

---

## Dataset

**Dataset:** IBM HR Analytics Employee Attrition Dataset

**Number of Records:** 1470

**Target Variable:**
- Attrition

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

---

## Project Structure

```text
Employee-Attrition-Analysis
│
├── data
├── images
├── models
├── src
│   ├── data_loader.py
│   ├── preprocessing.py
│   ├── eda.py
│   ├── model.py
│   ├── evaluation.py
│   ├── save_model.py
│   └── dashboard.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Machine Learning Models

- Logistic Regression
- Random Forest Classifier

---

## Model Performance

### Logistic Regression (Best Model)

| Metric | Value |
|--------|------:|
| Accuracy | **87.07%** |
| Precision | **69.57%** |
| Recall | **34.04%** |
| F1 Score | **45.71%** |
| ROC-AUC | **65.60%** |

### Random Forest

| Metric | Value |
|--------|------:|
| Accuracy | **82.65%** |
| Precision | **33.33%** |
| Recall | **8.51%** |
| F1 Score | **13.56%** |
| ROC-AUC | **52.64%** |

**Best Performing Model:** Logistic Regression

---

## Generated Visualizations

- Employee Attrition Distribution
- Gender vs Attrition
- Department vs Attrition
- Job Role vs Attrition
- HR Analytics Dashboard with KPIs

---

## Business Insights

- Employees working overtime show a higher likelihood of attrition.
- Certain departments and job roles experience higher attrition than others.
- Logistic Regression performed better than Random Forest for this dataset.
- HR managers can use predictive analytics to identify employees who may require additional engagement and retention efforts.
- The HR Analytics Dashboard provides quick insights into workforce composition and attrition trends.

---

## Project Visualizations

### Employee Attrition Distribution

![Employee Attrition Distribution](images/attrition_distribution.png)

### Gender vs Attrition

![Gender vs Attrition](images/gender_vs_attrition.png)

### Department vs Attrition

![Department vs Attrition](images/department_vs_attrition.png)

### Job Role vs Attrition

![Job Role vs Attrition](images/jobrole_vs_attrition.png)

### HR Analytics Dashboard

![HR Dashboard](images/hr_dashboard.png)

---

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/AfraNibras/Employee-Attrition-Analysis.git
```

### 2. Navigate to the project folder

```bash
cd Employee-Attrition-Analysis
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

---

## Future Improvements

- Improve model performance using feature engineering.
- Compare additional machine learning algorithms such as XGBoost.
- Build an interactive dashboard using Power BI or Streamlit.
- Deploy the model as a web application.

---

## Author

**Afra Nibras**

B.Tech Computer Science Engineering (AI & ML)
GitHub: https://github.com/AfraNibras