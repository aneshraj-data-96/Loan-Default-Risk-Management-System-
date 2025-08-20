# 🏦 Loan Default Risk Management System

A predictive analytics solution designed to assess loan default risk across diverse customer segments. This system empowers financial institutions with data-driven insights, risk modeling, and interactive dashboards to enhance credit decisioning and minimize default rates.

---

## 🧠 Project Overview

Financial institutions face challenges in identifying high-risk applicants and managing loan portfolios effectively. This project analyzes **1,000,000+ loan applications** to uncover default patterns, predict risk levels, and visualize key financial metrics.

**Key Objectives:**
- Clean and preprocess large-scale loan data  
- Engineer features for modeling and dashboarding  
- Build classification models to predict loan default  
- Deploy interactive dashboards for stakeholder use  

---

## 📁 Project Structure

| File Name                              | Description                                                                 |
|----------------------------------------|-----------------------------------------------------------------------------|
| `cleaned_loandefault.csv`              | Preprocessed dataset with feature engineering                              |
| `loan Default risk managemnt cleaned.csv` | Alternate cleaned dataset version                                        |
| `loan_risk_model.pkl`                  | Trained model for predicting loan default                                  |
| `model_features.pkl`                   | Feature list used in model training                                        |
| `loandefault.sql`                      | SQL queries for data extraction and filtering                              |
| `sqlconnect.py`                        | Python script for SQL database connection                                  |
| `app.py`                               | Streamlit app for dashboard deployment                                     |
| `finance_dashboard.py`                 | Additional dashboard for financial KPIs                                    |
| `test_request.py`                      | Script for model testing and API simulation                                |
| `Loan Default Risk Management System.ipynb` | Jupyter notebook with EDA, modeling, and insights                     |

---

## 🧹 Data Preprocessing

- Converted `Application_Date` to datetime format  
- Calculated `Debt_to_Income` and `Income_Loan_Ratio`  
- Imputed missing values in `Property_Ownership`  
- One-hot encoded categorical features (`Employment_Status`, `Region`, etc.)  
- Removed outliers and normalized financial metrics  

---

## 📈 Exploratory Data Analysis

- Default trends by region, credit score, and loan purpose  
- Income vs. loan amount correlation  
- Approval channel impact on default rates  
- Distribution of monthly installments and loan terms  

---

## 🤖 Modeling Approach

- **Target Variable**: `Defaulted`  
- **Algorithms Used**: Logistic Regression, Random Forest, XGBoost  
- **Evaluation Metrics**: Accuracy, Precision, Recall, F1-Score, ROC-AUC  
- **Feature Importance**: Credit Score, Debt-to-Income, Past Defaults, Loan Amount  

---

## 📊 Dashboard Overview

Built using **Streamlit**, the dashboard includes:

- 🧍 Customer-level risk summary  
- 📊 Credit score and income distribution  
- 🗺️ Regional default heatmaps  
- 🔮 Default prediction tool  
- 📅 Application timeline analysis  

> _Add your hosted dashboard screenshot or link here once available._

---

## 🚀 Deployment

- Model serialized with `joblib` as `loan_risk_model.pkl`  
- Dashboard deployed via **Streamlit Cloud**  
- SQL integration for dynamic data updates  
- Git LFS used for large file management  

---

## 🧠 Business Impact

- Flags high-risk applicants before loan approval  
- Improves portfolio health and reduces NPA rates  
- Enables real-time credit risk monitoring  
- Supports data-driven lending strategy  

---

## 🛠️ Tech Stack

- **Python**: Pandas, NumPy, Scikit-learn, Streamlit  
- **SQL**: Data extraction and filtering  
- **Visualization**: Matplotlib, Seaborn, Plotly  
- **Deployment**: Streamlit Cloud, GitHub, Git LFS  

---

## 📌 Future Enhancements

- Integrate real-time credit bureau APIs  
- Add explainability via SHAP or LIME  
- Enable user-uploaded loan applications for prediction  
- Expand dashboard to include repayment forecasting  

---

## 👤 Author

Anesh Raj
