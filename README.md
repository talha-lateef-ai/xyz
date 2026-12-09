
# 🏠 House Price Prediction

## Project Overview
House Price Prediction is a Machine Learning project
that predicts house prices using Linear Regression.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## Dataset Features
1. Area (Square Feet)
2. Bedrooms
3. Bathrooms
4. Price (Target Variable)

## Machine Learning Algorithm
Linear Regression

## Project Files
- app.py
- training.py
- dataset.csv
- model.pkl
- requirements.txt
- README.md

## Installation

Install required libraries:

```bash
pip install -r requirements.txt
```

## Train Model

```bash
python training.py
```

## Run Application

```bash
streamlit run app.py
```

## Model Working
1. Load house dataset.
2. Separate features and target.
3. Split dataset into training and testing.
4. Train Linear Regression model.
5. Predict house prices.
6. Save trained model as model.pkl.

## Output
The application predicts house prices
based on area, bedrooms and bathrooms.

## Author
Machine Learning Student

## Note
This project uses a small synthetic dataset
for educational purposes.
