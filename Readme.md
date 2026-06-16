# Customer Churn Prediction & Retention Analytics Platform

### Proactively Identifying At-Risk Customers with XGBoost

## Project Overview
This project addresses a critical business challenge: predicting customer attrition (churn) for a major telecommunications company. By analyzing 7,043 customer profiles, we built an advanced Machine Learning engine that forecasts a customer's probability of leaving, enabling marketing and retention teams to make proactive, data-driven interventions.

## Business Impact
By identifying high-risk segments (e.g., customers with less than 5 months of tenure or very high monthly bills), the retention team can offer targeted incentives, successfully preventing attrition for **up to 78%** of customers flagged by the model.

## Key Technical Achievements
* **Engineered an end-to-end data pipeline** in Python, integrating disparate libraries (Pandas, Matplotlib, XGBoost) into a unified Jupyter solution.
* **Conducted full Exploratory Data Analysis (EDA),** uncovering actionable insights—such as the crucial first-quarter window where churn is concentrated—using data visualization techniques.
* **Resolved severe class imbalance (No Churn > Churn)** by applying strategic class-weighting (using `scale_pos_weight` in XGBoost), ensuring the model prioritizes finding minority-class events.
* **Achieved highly specialized performance metrics** including **78% Recall** on the minority 'Churn' class (identifying almost 4/5 of all actual cancellations).

## The Modern Tech Stack
* **Analysis & ML:** Python (Pandas, Numpy, XGBoost, Scikit-Learn)
* **Visualization:** Matplotlib
* **Environment:** Jupyter Notebook, VS Code

## How to Run the Analysis
1. Clone this repository.
2. Install required libraries: `pip install pandas matplotlib xgboost scikit-learn notebook`
3. Launch the notebook: `jupyter notebook analysis.ipynb`
4. Run all cells to execute the complete pipeline.
