import numpy as np

def optimize_greedy(expected_returns, cov_matrix, latest_prices, budget=10000.0):
    """
    Greedy Algorithm:
    Ranks stocks by their expected return-to-risk ratio (similar to Sharpe Ratio but individual)
    and buys as much as possible of the highest-ranked stocks until the budget is exhausted.
    
    Args:
        expected_returns: Series of expected returns
        cov_matrix: DataFrame of covariance matrix
        latest_prices: Series of latest prices
        budget: Total budget available
        
    Returns:
        Dictionary with allocations and estimated performance
    """
    tickers = expected_returns.index.tolist()
    
    # Calculate individual risks (standard deviations)
    risks = np.sqrt(np.diag(cov_matrix))
    
    # Calculate Return-to-Risk ratio
    ratios = expected_returns / risks
    
    # Sort stocks by ratio descending
    ranked_indices = np.argsort(ratios)[::-1]
    
    allocation = {ticker: 0.0 for ticker in tickers}
    remaining_budget = budget
    
    for idx in ranked_indices:
        ticker = tickers[idx]
        price = latest_prices[ticker]
        
        if price > 0 and remaining_budget >= price:
            # Buy as many shares as possible
            shares_to_buy = int(remaining_budget // price)
            if shares_to_buy > 0:
                allocation[ticker] = float(shares_to_buy)
                remaining_budget -= shares_to_buy * price
                
    # Calculate portfolio expected return and risk
    weights = np.array([allocation[t] * latest_prices[t] for t in tickers])
    total_invested = np.sum(weights)
    
    if total_invested > 0:
        weights = weights / total_invested
        port_return = np.sum(weights * expected_returns.values)
        port_risk = np.sqrt(np.dot(weights.T, np.dot(cov_matrix.values, weights)))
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
            "remaining_budget": float(remaining_budget)
        }
    }
