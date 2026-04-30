import numpy as np

def optimize_dp_knapsack(expected_returns, cov_matrix, latest_prices, budget=10000.0):
    """
    DP 0/1 Knapsack Algorithm:
    Finds the optimal combination of 1 share per stock to maximize expected return
    without exceeding the budget constraint.
    
    Args:
        expected_returns: Series of expected returns
        cov_matrix: DataFrame of covariance matrix
        latest_prices: Series of latest prices
        budget: Total budget available
        
    Returns:
        Dictionary with allocations and estimated performance
    """
    tickers = expected_returns.index.tolist()
    n = len(tickers)
    
    scale = 100
    int_budget = int(budget * scale)
    
    weights = [int(latest_prices[t] * scale) for t in tickers]
    
    values = []
    for t in tickers:
        ret = expected_returns[t]
        values.append(max(0, ret)) 
        
    dp = np.zeros(int_budget + 1, dtype=float)
    keep = np.zeros((n, int_budget + 1), dtype=bool)
    
    for i in range(n):
        w = weights[i]
        v = values[i]
        
        for j in range(int_budget, w - 1, -1):
            if dp[j - w] + v > dp[j]:
                dp[j] = dp[j - w] + v
                keep[i][j] = True
                
    allocation = {ticker: 0.0 for ticker in tickers}
    curr_weight = int_budget
    
    for i in range(n - 1, -1, -1):
        if keep[i][curr_weight]:
            allocation[tickers[i]] = 1.0
            curr_weight -= weights[i]
            
    port_weights = np.array([allocation[t] * latest_prices[t] for t in tickers])
    total_invested = np.sum(port_weights)
    
    if total_invested > 0:
        norm_weights = port_weights / total_invested
        port_return = np.sum(norm_weights * expected_returns.values)
        port_risk = np.sqrt(np.dot(norm_weights.T, np.dot(cov_matrix.values, norm_weights)))
        sharpe = port_return / port_risk if port_risk > 0 else 0
    else:
        port_return = 0
        port_risk = 0
        sharpe = 0
        
    return {
        "allocation": allocation,
        "metrics": {
            "expected_return": float(port_return),
            "risk": float(port_risk),
            "sharpe_ratio": float(sharpe),
            "invested": float(total_invested),
            "remaining_budget": float(budget - total_invested)
        }
    }
