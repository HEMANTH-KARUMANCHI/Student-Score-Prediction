# Student-Score-Prediction

# 📊 Student Score Prediction using Linear Regression

## Overview
  This project demonstrates a simple Machine Learning model that predicts student marks based on the number of hours studied.

  It uses **Linear Regression**, one of the fundamental algorithms in supervised learning, to understand the relationship between study time and performance.


## Problem Statement
  Predict the marks of a student by using the given number of hours they studied.



## Dataset
  A small dataset containing:
  - Study Hours
  - Marks Scored

Example:

| Hours | Marks |
|------|------|
| 1    | 20   |
| 5    | 55   |
| 10   | 95   |



## Tech Stack
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn




## Machine Learning Concepts Used (workflow)
  - Supervised Learning
  - Linear Regression
  - Train-Test Split
  - Model Training
  - Model Evaluation



## Model
  The model follows the equation:
  
  y = mx + c
  
  Where:
  - y → Predicted Marks
  - x → Study Hours
  - m → Slope (learning rate of marks per hour)
  - c → Intercept



## Results
  - Slope (m): ~8.44  (approx)
  - Intercept (c): ~11.03  (approx)


### Evaluation Metrics:
  - Mean Absolute Error (MAE): ~2.93  (approx)
  - Mean Squared Error (MSE): ~8.59  (approx)
  
  The model performs well with very low prediction error.



## Visualization
  The project includes plots:
  - Scatter plot of actual data
  - Regression line showing predictions
