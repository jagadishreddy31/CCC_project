import numpy as np

def optimize_genetic(expected_returns, cov_matrix, latest_prices, budget=10000.0, pop_size=100, generations=50):
    """
    Genetic Algorithm:
    Evolves portfolio weights to maximize the Sharpe Ratio.
    """
    n_assets = len(expected_returns)
    tickers = expected_returns.index.tolist()
    
    population = np.random.rand(pop_size, n_assets)
    population = population / population.sum(axis=1)[:, np.newaxis]
    
    def calculate_fitness(pop):
        returns = np.dot(pop, expected_returns.values)
        risks = np.array([np.sqrt(np.dot(w.T, np.dot(cov_matrix.values, w))) for w in pop])
        sharpes = np.divide(returns, risks, out=np.zeros_like(returns), where=risks!=0)
        return sharpes
        
    for gen in range(generations):
        fitness = calculate_fitness(population)
        
        parents_indices = np.random.choice(pop_size, size=(pop_size, 2))
        parents_fitness = fitness[parents_indices]
        winners_indices = parents_indices[np.arange(pop_size), np.argmax(parents_fitness, axis=1)]
        parents = population[winners_indices]
        
        children = parents.copy()
        
        for i in range(0, pop_size, 2):
            if i + 1 < pop_size:
                mask = np.random.rand(n_assets) > 0.5
                children[i, mask] = parents[i+1, mask]
                children[i+1, mask] = parents[i, mask]
                
        mutation_rate = 0.1
        mutation_mask = np.random.rand(pop_size, n_assets) < mutation_rate
        mutations = np.random.rand(pop_size, n_assets) * 0.1
        children += mutation_mask * mutations
        
        children = np.clip(children, 0, 1) 
        children = children / children.sum(axis=1)[:, np.newaxis]
        
        best_idx = np.argmax(fitness)
        children[0] = population[best_idx]
        
        population = children
        
    fitness = calculate_fitness(population)
    best_idx = np.argmax(fitness)
    best_weights = population[best_idx]
    
    allocation = {}
    total_invested = 0
    for i, ticker in enumerate(tickers):
        target_amount = best_weights[i] * budget
        price = latest_prices[ticker]
        shares = int(target_amount // price) if price > 0 else 0
        allocation[ticker] = float(shares)
        total_invested += shares * price
        
    actual_weights = np.array([allocation[t] * latest_prices[t] for t in tickers])
    if total_invested > 0:
        actual_weights = actual_weights / total_invested
        port_return = np.sum(actual_weights * expected_returns.values)
        port_risk = np.sqrt(np.dot(actual_weights.T, np.dot(cov_matrix.values, actual_weights)))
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
