import React, { useState } from 'react';
import Dashboard from './components/Dashboard';
import { Activity, RefreshCw } from 'lucide-react';

function App() {
  const [tickers, setTickers] = useState('AAPL, MSFT, GOOGL, NVDA, AMZN');
  const [budget, setBudget] = useState('10000');
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState('');

  const handleOptimize = async () => {
    try {
      setLoading(true);
      setError('');
      
      const tickerList = tickers.split(',').map(t => t.trim().toUpperCase()).filter(t => t);
      if (tickerList.length === 0) {
        throw new Error('Please enter at least one valid ticker symbol.');
      }
      
      const response = await fetch('http://localhost:8000/api/optimize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          tickers: tickerList,
          budget: parseFloat(budget)
        })
      });
      
      if (!response.ok) {
        const errData = await response.json();
        throw new Error(errData.detail || 'Failed to optimize portfolio');
      }
      
      const data = await response.json();
      setResults(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container">
      <header className="flex flex-col items-center justify-center gap-4 text-center mb-8">
        <div className="flex items-center gap-2">
          <Activity size={40} color="var(--accent-green)" />
          <h1 className="text-2xl font-bold">Advanced Stock Portfolio Optimizer</h1>
        </div>
        <p className="text-muted">Compare advanced algorithms (Greedy, DP Knapsack, Genetic) with Monte Carlo simulations</p>
      </header>

      <div className="panel mb-8">
        <div className="grid grid-cols-3 gap-4 items-center">
          <div className="flex flex-col gap-2">
            <label className="text-sm text-muted">Stock Tickers (comma separated)</label>
            <input 
              type="text" 
              value={tickers} 
              onChange={(e) => setTickers(e.target.value)} 
              placeholder="AAPL, MSFT, TSLA"
            />
          </div>
          <div className="flex flex-col gap-2">
            <label className="text-sm text-muted">Total Budget ($)</label>
            <input 
              type="number" 
              value={budget} 
              onChange={(e) => setBudget(e.target.value)} 
              placeholder="10000"
            />
          </div>
          <div className="flex items-end justify-center" style={{ height: '100%' }}>
            <button 
              onClick={handleOptimize} 
              disabled={loading}
              style={{ width: '100%', height: '46px' }}
            >
              {loading ? (
                <>
                  <RefreshCw size={18} className="animate-spin" style={{ animation: 'spin 1s linear infinite' }} />
                  Optimizing...
                </>
              ) : 'Run Optimization Algorithms'}
            </button>
          </div>
        </div>
        {error && <div className="text-red mt-4 text-center">{error}</div>}
      </div>

      <style dangerouslySetInnerHTML={{__html: `
        @keyframes spin {
          100% { transform: rotate(360deg); }
        }
      `}} />

      {results && <Dashboard results={results} />}
    </div>
  );
}

export default App;
