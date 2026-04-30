import numpy as np

def simulate_monte_carlo(allocation, latest_prices, expected_returns, cov_matrix, days=252, simulations=100):
    """
    Monte Carlo Simulation:
    Uses Geometric Brownian Motion (GBM) to simulate future paths of the portfolio.
    """
    tickers = list(allocation.keys())
    
    initial_value = sum(allocation[t] * latest_prices[t] for t in tickers)
    
    if initial_value == 0:
        return [ [0]*days for _ in range(simulations) ]
        
    weights = np.array([allocation[t] * latest_prices[t] for t in tickers]) / initial_value
    
    port_ann_return = np.sum(weights * expected_returns.values)
    port_ann_volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix.values, weights)))
    
    daily_return = port_ann_return / 252
    daily_volatility = port_ann_volatility / np.sqrt(252)
    
    paths = []
    
    for _ in range(simulations):
        path = [initial_value]
        for _ in range(days - 1):
            drift = daily_return - 0.5 * (daily_volatility ** 2)
            shock = daily_volatility * np.random.normal()
            next_value = path[-1] * np.exp(drift + shock)
            path.append(float(next_value))
        paths.append(path)
        
    return paths
