import yfinance as yf
import pandas as pd
import numpy as np

def fetch_stock_data(tickers, period="1y"):
    """
    Fetches historical stock data from Yahoo Finance and calculates daily returns.
    """
    data = yf.download(tickers, period=period, progress=False)
    # yfinance returns a MultiIndex DataFrame if multiple tickers are passed.
    # We want the 'Adj Close' or 'Close' prices.
    if 'Adj Close' in data.columns:
        prices = data['Adj Close']
    elif 'Close' in data.columns:
        prices = data['Close']
    else:
        prices = data
        
    if isinstance(prices, pd.Series):
        prices = prices.to_frame(name=tickers[0])
        
    # Calculate daily returns
    returns = prices.pct_change().dropna()
    
    # Calculate expected annual returns and annualized covariance matrix
    # Assuming 252 trading days in a year
    expected_returns = returns.mean() * 252
    cov_matrix = returns.cov() * 252
    
    # Get latest prices
    latest_prices = prices.iloc[-1]
    
    return expected_returns, cov_matrix, latest_prices, prices
