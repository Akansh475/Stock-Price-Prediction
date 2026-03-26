import yfinance as yf
import numpy as np

def load_data():
    data = yf.download("PAYTM.NS", start="2020-01-01")
    return data

def create_features(data, window_size=11):
    close_prices = data['Close'].values

    X = []
    y = []

    for i in range(len(close_prices) - window_size):
        X.append(close_prices[i:i+window_size])
        y.append(close_prices[i+window_size])

    X = np.array(X)
    y = np.array(y)

    X = X.reshape(X.shape[0], X.shape[1])
    y = y.reshape(-1)

    return X, y