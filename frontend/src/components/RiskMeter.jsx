import React from 'react';

const RiskMeter = ({ risk }) => {
  const maxRisk = 0.5;
  const percentage = Math.min((risk / maxRisk) * 100, 100);
  
  let color = 'var(--accent-green)';
  let label = 'Low Risk';
  if (risk > 0.15) {
    color = '#f59e0b';
    label = 'Moderate Risk';
  }
  if (risk > 0.25) {
    color = 'var(--accent-red)';
    label = 'High Risk';
  }

  return (
    <div className="flex flex-col items-center gap-2">
      <div className="text-sm text-muted">Portfolio Risk (Volatility)</div>
      <div style={{ position: 'relative', width: '100%', height: '10px', background: 'var(--bg-dark)', borderRadius: '5px', overflow: 'hidden' }}>
        <div style={{
          position: 'absolute',
          top: 0,
          left: 0,
          height: '100%',
          width: `${percentage}%`,
          background: color,
          transition: 'width 0.5s ease-in-out, background 0.5s'
        }} />
      </div>
      <div className="flex justify-between w-full">
        <span className="text-xs text-muted">0%</span>
        <span className="text-sm font-bold" style={{ color }}>{label} ({(risk * 100).toFixed(1)}%)</span>
        <span className="text-xs text-muted">50%+</span>
      </div>
    </div>
  );
};

export default RiskMeter;
