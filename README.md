# 📈 Stock Price Prediction using Linear Regression

## 📌 Overview

This project predicts the next day's closing stock price of Paytm (One97 Communications Ltd.) using a Linear Regression model. The prediction is based on the previous 11 days of historical closing prices.

The goal of this project is to understand how machine learning can be applied to time-series financial data and to evaluate the effectiveness of a simple regression model.

---

## 🚀 Features

* Real-time stock data fetching using `yfinance`
* Time-series feature engineering (11-day window)
* Linear Regression model for prediction
* Model evaluation using MAE and MSE
* Visualization of actual vs predicted prices
* Clean and modular code structure

---

## 🧠 How It Works

### 1. Data Collection

* Stock data is fetched using `yfinance`
* Dataset includes Open, High, Low, Close, Volume
* Only **Close price** is used for prediction

### 2. Feature Engineering

* Last 11 days' closing prices are used as input (X)
* Next day closing price is the output (y)

Example:
Input: [Day1, Day2, ..., Day11]
Output: Day12

---

### 3. Model Training

* Linear Regression is used
* Data is split:

  * 80% Training
  * 20% Testing

---

### 4. Prediction & Evaluation

* Model predicts unseen data
* Evaluation metrics:

  * MAE (Mean Absolute Error)
  * MSE (Mean Squared Error)

---

### 5. Visualization

* Graph comparing:

  * Actual Prices
  * Predicted Prices

---

##  Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* yfinance

---

##  Project Structure

```
stock-price-prediction/
│
├── main.py        # Main execution file
├── models.py      # Model training and prediction
├── utils.py       # Data loading and feature engineering
├── README.md      # Project documentation
└── venv/          # Virtual environment
```

---

##  Limitations

* Linear Regression assumes linear relationships
* Stock prices are highly volatile and non-linear
* Model does not consider:

  * News
  * Market sentiment
  * Economic indicators

---

##  Future Improvements

* Use advanced models like LSTM or ARIMA
* Add technical indicators (RSI, Moving Average)
* Include sentiment analysis from news data

---

##  Conclusion

The model is able to capture general trends in stock prices but struggles with sudden fluctuations. This highlights the limitations of using simple models for complex financial data.

---

##  Author

Akansh

---
