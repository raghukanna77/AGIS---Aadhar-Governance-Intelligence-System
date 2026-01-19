import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

function SilentFailureMap({ regions }) {
  // Sort by risk score
  const sortedRegions = [...regions].sort((a, b) => b.silent_failure_score - a.silent_failure_score);

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'CRITICAL': return '#dc3545';
      case 'HIGH': return '#fd7e14';
      case 'MEDIUM': return '#ffc107';
      case 'LOW': return '#28a745';
      default: return '#6c757d';
    }
  };

  const getRiskPercentage = (score) => Math.round(score * 100);

  return (
    <div className="component">
      <section className="silent-failures-grid">
        <div className="region-cards">
          {sortedRegions.map((region, idx) => (
            <div key={idx} className={`region-card severity-${region.severity.toLowerCase()}`}>
              <div className="card-header">
                <h4>{region.region}</h4>
                <span className="severity-badge">{region.severity}</span>
              </div>
              <div className="card-body">
                <div className="metric-row">
                  <label>Silent Failure Score:</label>
                  <strong>{region.silent_failure_score}</strong>
                </div>
                <div className="metric-row">
                  <label>Latest Enrolment:</label>
                  <span>{region.latest_enrolment}</span>
                </div>
                <div className="metric-row">
                  <label>Baseline:</label>
                  <span>{region.baseline_enrolment}</span>
                </div>
                <div className="metric-row">
                  <label>Enrolment Gap:</label>
                  <strong className="gap-value">-{region.enrolment_gap}</strong>
                </div>
                <div className="metric-row">
                  <label>Population:</label>
                  <span>{(region.population_served / 1e6).toFixed(1)}M</span>
                </div>
                {region.risk_factors.length > 0 && (
                  <div className="risk-factors">
                    <label>Risk Factors:</label>
                    <ul>
                      {region.risk_factors.map((factor, i) => (
                        <li key={i}>{factor}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="visualization">
        <h3>Silent Failure Score Distribution</h3>
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={sortedRegions}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="region" angle={-45} textAnchor="end" height={100} />
            <YAxis label={{ value: 'Silent Failure Score', angle: -90, position: 'insideLeft' }} />
            <Tooltip 
              formatter={(value) => value.toFixed(3)}
              labelFormatter={(label) => `Region: ${label}`}
            />
            <Bar 
              dataKey="silent_failure_score" 
              fill="#dc3545"
              radius={[8, 8, 0, 0]}
            />
          </BarChart>
        </ResponsiveContainer>
      </section>
    </div>
  );
}

export default SilentFailureMap;
