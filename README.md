# ds-ev-range-analysis
# ELECTRIC VEHICLE RANGE PREDICTION AND COMPARISON

## 1. Project Overview
This project focuses on analyzing electric vehicle (EV) specifications and predicting their driving range using Machine Learning. It also provides an interactive web application developed using Streamlit, allowing users to compare different electric vehicles based on their technical specifications.

## 2. Objectives
- Clean and preprocess electric vehicle datasets.
- Perform Exploratory Data Analysis (EDA).
- Identify important factors that influence EV driving range.
- Build a Linear Regression model for range prediction.
- Compare multiple Machine Learning models.
- Develop an interactive EV comparison and range prediction application.

## 3. Dataset Description

This project uses the Electric Vehicle Specifications Dataset 2025, which contains technical specifications of electric vehicles from different manufacturers.
Dataset Information
Dataset Name: Electric Vehicle Specifications Dataset 2025
Dataset File: electric_vehicles_spec_2025.csv.csv
Total Records: 478
Total Columns: 22
Data Format: CSV (Comma-Separated Values)
Data Type: Structured Tabular Data

## 4. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook
- Git and GitHub

## 5. Project Methodology
1. Dataset collection.
2. Data inspection and understanding.
3. Data cleaning and preprocessing.
4. Exploratory Data Analysis.
5. Feature selection.
6. Model training using Linear Regression and Random Forest Regression.
7. Model evaluation using MAE, MSE, RMSE, and R² score.
8. Saving the trained Random Forest model.
9. Developing and running the Streamlit application.

## 6. Machine Learning Models
The following models were implemented:
- Linear Regression
- Random Forest Regression

Random Forest achieved better test-set performance in the current evaluation.

## 7. Application Features
- Predicts EV driving range based on user-entered specifications.
- Allows users to compare two electric vehicle models.
- Displays battery capacity, driving range, efficiency, and top speed.
- Provides an interactive and user-friendly interface.

## 8. How to Run the Project

### Step 1: Install Required Libraries

pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib


### Step 2: Run the Streamlit Application
Open the project folder in the terminal and execute:


python3 -m streamlit run app.py


### Step 3: Open the Application
Open the local URL displayed in the terminal in your web browser.

## 9. Expected Outcome
The project provides an interactive platform for predicting electric vehicle driving range and comparing vehicle specifications. It also demonstrates how data preprocessing, visualization, and Machine Learning can be applied to electric vehicle data.

## 10. Future Enhancements
- Include additional EV datasets.
- Improve prediction accuracy through hyperparameter tuning and cross-validation.
- Add more vehicle comparison features.
- Improve application design and visualization.

## 11. Conclusion
This project demonstrates the application of Data Science and Machine Learning in the electric vehicle domain. It combines data cleaning, exploratory analysis, model development, evaluation, and web application deployment into one complete workflow.