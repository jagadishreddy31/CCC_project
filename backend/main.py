from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any

from services import fetch_stock_data
from algorithms.greedy import optimize_greedy
from algorithms.dp_knapsack import optimize_dp_knapsack
from algorithms.genetic import optimize_genetic
from algorithms.monte_carlo import simulate_monte_carlo

app = FastAPI(title="Advanced Stock Portfolio Optimizer")

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class OptimizeRequest(BaseModel):
    tickers: List[str]
    budget: float
    
class OptimizeResponse(BaseModel):
    greedy: Dict[str, Any]
    dp_knapsack: Dict[str, Any]
    genetic: Dict[str, Any]
    monte_carlo_paths: Dict[str, List[List[float]]]
    latest_prices: Dict[str, float]

@app.post("/api/optimize", response_model=OptimizeResponse)
async def optimize_portfolio(req: OptimizeRequest):
    if not req.tickers:
        raise HTTPException(status_code=400, detail="Tickers list cannot be empty")
        
    try:
        expected_returns, cov_matrix, latest_prices, prices_df = fetch_stock_data(req.tickers, period="1y")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error fetching data: {str(e)}")
        
    # Run algorithms
    greedy_res = optimize_greedy(expected_returns, cov_matrix, latest_prices, req.budget)
    dp_res = optimize_dp_knapsack(expected_returns, cov_matrix, latest_prices, req.budget)
    genetic_res = optimize_genetic(expected_returns, cov_matrix, latest_prices, req.budget)
    
    # Run Monte Carlo for each algorithm's allocation
    mc_greedy = simulate_monte_carlo(greedy_res['allocation'], latest_prices, expected_returns, cov_matrix)
    mc_dp = simulate_monte_carlo(dp_res['allocation'], latest_prices, expected_returns, cov_matrix)
    mc_genetic = simulate_monte_carlo(genetic_res['allocation'], latest_prices, expected_returns, cov_matrix)
    
    return {
        "greedy": greedy_res,
        "dp_knapsack": dp_res,
        "genetic": genetic_res,
        "monte_carlo_paths": {
            "greedy": mc_greedy,
            "dp_knapsack": mc_dp,
            "genetic": mc_genetic
        },
        "latest_prices": latest_prices.to_dict()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
