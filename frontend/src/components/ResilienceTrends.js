import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function ResilienceTrends({ regions }) {
  const sortedRegions = [...regions].sort((a, b) => a.sri_score - b.sri_score);

  const getResilienceColor = (resilience) => {
    switch (resilience) {
      case 'EXCELLENT': return '#28a745';
      case 'GOOD': return '#17a2b8';
      case 'FAIR': return '#ffc107';
      case 'POOR': return '#dc3545';
      default: return '#6c757d';
    }
  };

  return (
    <div className="component">
      <section className="resilience-grid">
        <div className="region-cards">
          {sortedRegions.map((region, idx) => (
            <div key={idx} className={`region-card resilience-${region.resilience.toLowerCase()}`}>
              <div className="card-header">
                <h4>{region.region}</h4>
                <span className="resilience-badge">{region.resilience}</span>
              </div>
              <div className="card-body">
                <div className="metric-row">
                  <label>SRI Score:</label>
                  <strong>{region.sri_score}</strong>
                </div>
                <div className="metric-row">
                  <label>Stress Duration:</label>
                  <span>{region.stress_duration_months} months</span>
                </div>
                <div className="metric-row">
                  <label>Recovery Time:</label>
                  <span>{region.recovery_time_months} months</span>
                </div>
                <div className="metric-row">
                  <label>Stress Events:</label>
                  <span>{region.stress_event_frequency}</span>
                </div>
                <div className="metric-row">
                  <label>Baseline Failure Rate:</label>
                  <span>{(region.baseline_failure_rate * 100).toFixed(2)}%</span>
                </div>
                <div className="metric-row">
                  <label>Current Failure Rate:</label>
                  <strong>{(region.current_failure_rate * 100).toFixed(2)}%</strong>
                </div>
                <div className="metric-row">
                  <label>Avg Retries/Update:</label>
                  <span>{region.avg_retries_per_update}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="visualization">
        <h3>Service Resilience Intelligence (SRI) Scores</h3>
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={sortedRegions}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="region" angle={-45} textAnchor="end" height={100} />
            <YAxis label={{ value: 'SRI Score', angle: -90, position: 'insideLeft' }} />
            <Tooltip formatter={(value) => value.toFixed(3)} />
            <Legend />
            <Line 
              type="monotone" 
              dataKey="sri_score" 
              stroke="#e74c3c" 
              dot={{ fill: '#e74c3c', r: 5 }}
              strokeWidth={2}
            />
            <Line 
              type="monotone" 
              dataKey="baseline_failure_rate" 
              stroke="#3498db" 
              dot={{ fill: '#3498db', r: 4 }}
              strokeWidth={1}
              strokeDasharray="5 5"
            />
          </LineChart>
        </ResponsiveContainer>
      </section>

      <section className="resilience-matrix">
        <h3>Resilience Status Summary</h3>
        <table className="status-table">
          <thead>
            <tr>
              <th>Region</th>
              <th>Status</th>
              <th>Recovery Time</th>
              <th>Stress Events</th>
              <th>Current Health</th>
            </tr>
          </thead>
          <tbody>
            {sortedRegions.map((region, idx) => (
              <tr key={idx} className={`resilience-${region.resilience.toLowerCase()}`}>
                <td><strong>{region.region}</strong></td>
                <td>{region.resilience}</td>
                <td>{region.recovery_time_months}m</td>
                <td>{region.stress_event_frequency}</td>
                <td>{(region.current_failure_rate * 100).toFixed(1)}% failures</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
}

export default ResilienceTrends;
