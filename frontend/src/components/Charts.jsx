import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

const Charts = ({ data, title }) => {
  if (!data || data.length === 0) return null;

  const pathsToShow = data.slice(0, 10);
  const days = pathsToShow[0].length;
  
  const chartData = [];
  for (let d = 0; d < days; d++) {
    const point = { day: d };
    pathsToShow.forEach((path, i) => {
      point[`path${i}`] = path[d];
    });
    chartData.push(point);
  }

  return (
    <div className="flex flex-col gap-4 mt-4">
      <h3 className="text-lg text-muted">{title}</h3>
      <div style={{ width: '100%', height: 200 }}>
        <ResponsiveContainer>
          <LineChart data={chartData} margin={{ top: 5, right: 5, left: 5, bottom: 5 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="var(--border-color)" />
            <XAxis dataKey="day" stroke="var(--text-muted)" tick={{ fill: 'var(--text-muted)' }} />
            <YAxis 
              domain={['auto', 'auto']} 
              stroke="var(--text-muted)" 
              tick={{ fill: 'var(--text-muted)' }} 
              tickFormatter={(val) => `$${val.toFixed(0)}`}
              width={60}
            />
            <Tooltip 
              contentStyle={{ backgroundColor: 'var(--bg-panel)', borderColor: 'var(--border-color)', color: 'var(--text-main)' }}
              itemStyle={{ color: 'var(--accent-green)' }}
              formatter={(value) => `$${Number(value).toFixed(2)}`}
              labelFormatter={(label) => `Day ${label}`}
            />
            {pathsToShow.map((_, i) => (
              <Line 
                key={i}
                type="monotone" 
                dataKey={`path${i}`} 
                stroke={i === 0 ? "var(--accent-blue)" : "rgba(59, 130, 246, 0.3)"} 
                dot={false} 
                strokeWidth={i === 0 ? 2 : 1}
              />
            ))}
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};

export default Charts;
