import React from 'react';
import RiskMeter from './RiskMeter';
import Charts from './Charts';

const Dashboard = ({ results }) => {
  if (!results) return null;

  const { greedy, dp_knapsack, genetic, monte_carlo_paths } = results;

  const AlgorithmCard = ({ title, data, mcPaths }) => (
    <div className="panel flex flex-col gap-4">
      <h2 className="text-xl text-center font-bold" style={{ color: 'var(--accent-blue)' }}>{title}</h2>
      
      <div className="flex justify-between items-center text-sm">
        <span className="text-muted">Expected Return:</span>
        <span className={data.metrics.expected_return > 0 ? "text-green font-bold" : "text-red font-bold"}>
          {(data.metrics.expected_return * 100).toFixed(2)}%
        </span>
      </div>
      
      <div className="flex justify-between items-center text-sm">
        <span className="text-muted">Sharpe Ratio:</span>
        <span className="font-bold">
          {data.metrics.sharpe_ratio.toFixed(2)}
        </span>
      </div>
      
      <div className="flex justify-between items-center text-sm">
        <span className="text-muted">Total Invested:</span>
        <span className="font-bold">${data.metrics.invested.toFixed(2)}</span>
      </div>
      
      <RiskMeter risk={data.metrics.risk} />
      
      <div className="mt-4">
        <h4 className="text-sm text-muted mb-2">Allocation (Shares):</h4>
        <div className="grid grid-cols-2 gap-2 text-sm">
          {Object.entries(data.allocation).map(([ticker, shares]) => (
            <div key={ticker} className="flex justify-between p-2 rounded" style={{ background: 'var(--bg-dark)' }}>
              <span className="font-bold">{ticker}</span>
              <span>{shares}</span>
            </div>
          ))}
        </div>
      </div>
      
      {mcPaths && <Charts data={mcPaths} title="Future Value Simulation (10 Paths)" />}
    </div>
  );

  return (
    <div className="grid grid-cols-3">
      <AlgorithmCard title="Greedy Allocation" data={greedy} mcPaths={monte_carlo_paths.greedy} />
      <AlgorithmCard title="DP Knapsack (0/1)" data={dp_knapsack} mcPaths={monte_carlo_paths.dp_knapsack} />
      <AlgorithmCard title="Genetic Algorithm" data={genetic} mcPaths={monte_carlo_paths.genetic} />
    </div>
  );
};

export default Dashboard;
