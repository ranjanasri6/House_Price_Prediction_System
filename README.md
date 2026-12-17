# 🏠 House Price Prediction System

## 📌 Project Overview

The House Price Prediction System is a Machine Learning application that predicts the estimated price of a house based on its property features.

It uses **Linear Regression**, a supervised machine learning algorithm, to estimate house prices based on area, number of bedrooms, bathrooms, and house age.

The project includes a Streamlit web interface that allows users to enter property details and instantly view the predicted house price.

## 🎯 Objectives

- Develop an end-to-end Machine Learning application.
- Clean and explore housing data using Pandas and NumPy.
- Train a Linear Regression model using Scikit-learn.
- Evaluate model performance using MAE and R² Score.
- Save and load the trained model using Pickle.
- Build an interactive web application using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Pickle
- Google Colab
- VS Code

## 📊 Dataset Description

The project uses a sample housing dataset containing the following features:

| Feature | Description |
|---|---|
| Area | House area in square feet |
| Bedrooms | Number of bedrooms |
| Bathrooms | Number of bathrooms |
| Age | Age of the house in years |
| Price | House price |

The dataset is created using sample housing records for model development and demonstration.

## 🤖 Machine Learning Model

**Algorithm:** Linear Regression

The model is trained using the selected property features to predict house prices.

Model evaluation:
- Mean Absolute Error (MAE)
- R² Score

The trained model is saved as `house_price_model.pkl` using Pickle and loaded into the Streamlit application.

## 💻 Application Features

- Interactive house area input.
- Bedroom and bathroom selection.
- House age selection.
- Instant house price prediction.
- Estimated price displayed in Indian Rupees (₹).

## 🚀 How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd House-Price-Prediction-System
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📷 Sample Prediction

Example input:

- Area: 2000 sq. ft
