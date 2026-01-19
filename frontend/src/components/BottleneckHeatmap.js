import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, Cell } from 'recharts';

function BottleneckHeatmap({ regions }) {
  const sortedRegions = [...regions].sort((a, b) => b.bottleneck_score - a.bottleneck_score);

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'CRITICAL': return '#dc3545';
      case 'HIGH': return '#fd7e14';
      case 'MEDIUM': return '#ffc107';
      case 'LOW': return '#28a745';
      default: return '#6c757d';
    }
  };

  return (
    <div className="component">
      <section className="bottleneck-grid">
        <div className="region-cards">
          {sortedRegions.map((region, idx) => (
            <div key={idx} className={`region-card bottleneck-${region.severity.toLowerCase()}`}>
              <div className="card-header">
                <h4>{region.region}</h4>
                <span className="severity-badge">{region.severity}</span>
              </div>
              <div className="card-body">
                <div className="metric-row">
                  <label>Bottleneck Score:</label>
                  <strong>{region.bottleneck_score}</strong>
                </div>
                <div className="metric-row">
                  <label>Processing Delays:</label>
                  <span>{region.processing_delay_months} months</span>
                </div>
                <div className="metric-row">
                  <label>Mobile Van Visits:</label>
                  <span>{region.mobile_van_visits}</span>
                </div>
                <div className="metric-row">
                  <label>Capacity Utilization:</label>
                  <div className="capacity-bar">
                    <div 
                      className="capacity-fill" 
                      style={{ width: `${Math.min(region.capacity_utilization, 100)}%` }}
                    >
                      {region.capacity_utilization.toFixed(0)}%
                    </div>
                  </div>
                </div>
                <div className="recommendation">
                  <label>Action Required:</label>
                  <p>{region.recommendation}</p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="visualization">
        <h3>Bottleneck Score Heatmap</h3>
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={sortedRegions}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="region" angle={-45} textAnchor="end" height={100} />
            <YAxis label={{ value: 'Bottleneck Score', angle: -90, position: 'insideLeft' }} />
            <Tooltip 
              formatter={(value) => value.toFixed(3)}
              labelFormatter={(label) => `Region: ${label}`}
            />
            <Bar dataKey="bottleneck_score" radius={[8, 8, 0, 0]}>
              {sortedRegions.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={getSeverityColor(entry.severity)} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </section>

      <section className="capacity-analysis">
        <h3>Capacity Utilization Analysis</h3>
        <table className="status-table">
          <thead>
            <tr>
              <th>Region</th>
              <th>Severity</th>
              <th>Bottleneck Score</th>
              <th>Van Visits</th>
              <th>Capacity %</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {sortedRegions.map((region, idx) => (
              <tr key={idx} className={`bottleneck-${region.severity.toLowerCase()}`}>
                <td><strong>{region.region}</strong></td>
                <td>{region.severity}</td>
                <td>{region.bottleneck_score.toFixed(3)}</td>
                <td>{region.mobile_van_visits}</td>
                <td>
                  <div className="small-capacity-bar">
                    <div 
                      className="capacity-fill" 
                      style={{ width: `${Math.min(region.capacity_utilization, 100)}%` }}
                    />
                  </div>
                  {region.capacity_utilization.toFixed(0)}%
                </td>
                <td>
                  {region.capacity_utilization > 80 ? '⚠️ Overloaded' : 
                   region.capacity_utilization > 60 ? '⏳ Stressed' :
                   region.capacity_utilization > 40 ? '🟡 Moderate' :
                   '✅ Available'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
}

export default BottleneckHeatmap;
