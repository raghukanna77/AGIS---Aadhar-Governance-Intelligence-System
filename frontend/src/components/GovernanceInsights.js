import React from 'react';

function GovernanceInsights({ insights }) {
  return (
    <div className="component governance-insights">
      {/* CRITICAL ALERTS */}
      {insights.critical_governance_alerts && insights.critical_governance_alerts.length > 0 && (
        <section className="insight-section critical-section">
          <h3>🚨 CRITICAL GOVERNANCE ALERTS</h3>
          <div className="alerts-container">
            {insights.critical_governance_alerts.map((alert, idx) => (
              <div key={idx} className="alert critical">
                <div className="alert-header">
                  <span className="alert-region">{alert.region}</span>
                  <span className="alert-priority">{alert.priority}</span>
                </div>
                <div className="alert-title">{alert.issue}</div>
                <div className="alert-description">{alert.description}</div>
                <div className="alert-action">
                  <strong>Required Action:</strong> {alert.action}
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* POLICY INTERVENTIONS */}
      {insights.policy_interventions && insights.policy_interventions.length > 0 && (
        <section className="insight-section intervention-section">
          <h3>📋 POLICY INTERVENTIONS RECOMMENDED</h3>
          <div className="interventions-container">
            {insights.policy_interventions.map((intervention, idx) => (
              <div key={idx} className="intervention-card">
                <div className="card-header">
                  <h4>{intervention.region}</h4>
                  <span className="intervention-type">{intervention.intervention}</span>
                </div>
                <div className="card-body">
                  <div className="intervention-row">
                    <label>Current State:</label>
                    <span>{intervention.current_state}</span>
                  </div>
                  <div className="intervention-row">
                    <label>Recommendation:</label>
                    <strong>{intervention.recommendation}</strong>
                  </div>
                  <div className="intervention-row">
                    <label>Governance Action:</label>
                    <span>{intervention.governance_action}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* CAPACITY PLANNING */}
      {insights.capacity_planning && insights.capacity_planning.length > 0 && (
        <section className="insight-section capacity-section">
          <h3>🏗️ CAPACITY PLANNING SIGNALS</h3>
          <div className="planning-container">
            {insights.capacity_planning.map((plan, idx) => (
              <div key={idx} className="planning-card">
                <div className="plan-region">{plan.region}</div>
                <div className="plan-details">
                  <div className="detail-row">
                    <label>Resilience Status:</label>
                    <span className={`status ${plan.resilience_status}`}>
                      {plan.resilience_status}
                    </span>
                  </div>
                  <div className="detail-row">
                    <label>Issue:</label>
                    <span>{plan.issue}</span>
                  </div>
                  <div className="detail-row">
                    <label>Planning Action:</label>
                    <strong>{plan.planning_action}</strong>
                  </div>
                  <div className="detail-row budget">
                    <label>Budget Impact:</label>
                    <span className="budget-tag">{plan.budget_implication}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* STAKEHOLDER ENGAGEMENT */}
      {insights.stakeholder_engagement && insights.stakeholder_engagement.length > 0 && (
        <section className="insight-section engagement-section">
          <h3>👥 STAKEHOLDER ENGAGEMENT SIGNALS</h3>
          <div className="engagement-container">
            {insights.stakeholder_engagement.map((engagement, idx) => (
              <div key={idx} className="engagement-card">
                <div className="card-header">
                  <h4>{engagement.region}</h4>
                  <span className="target">{engagement.target_audience}</span>
                </div>
                <div className="card-body">
                  <div className="engagement-action">{engagement.action}</div>
                  <div className="engagement-justification">
                    <strong>Justification:</strong> {engagement.justification}
                  </div>
                  {engagement.suggested_channels && (
                    <div className="suggested-channels">
                      <strong>Suggested Channels:</strong>
                      <ul>
                        {engagement.suggested_channels.map((channel, i) => (
                          <li key={i}>{channel}</li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              </div>
            ))}
          </div>
        </section>
      )}

      {/* SYSTEM RESILIENCE ASSESSMENT */}
      {insights.system_resilience_assessment && (
        <section className="insight-section resilience-assessment">
          <h3>💪 SYSTEM RESILIENCE ASSESSMENT</h3>
          <div className="resilience-summary">
            <div className="resilience-metric">
              <div className="metric-label">Overall Resilience Score</div>
              <div className="metric-value">
                {insights.system_resilience_assessment.overall_resilience_score}
              </div>
            </div>
            <div className="resilience-metric">
              <div className="metric-label">System Status</div>
              <div className={`metric-status ${insights.system_resilience_assessment.resilience_status}`}>
                {insights.system_resilience_assessment.resilience_status}
              </div>
            </div>
            {insights.system_resilience_assessment.stress_prone_regions && 
             insights.system_resilience_assessment.stress_prone_regions.length > 0 && (
              <div className="stress-regions">
                <strong>Stress-Prone Regions:</strong>
                <div className="region-list">
                  {insights.system_resilience_assessment.stress_prone_regions.map((region, idx) => (
                    <span key={idx} className="region-tag">{region}</span>
                  ))}
                </div>
              </div>
            )}
            <div className="resilience-recommendation">
              <strong>Strategic Recommendation:</strong>
              <p>{insights.system_resilience_assessment.recommendation}</p>
            </div>
          </div>
        </section>
      )}

      {/* GOVERNANCE PERIOD */}
      {insights.governance_period && (
        <section className="governance-metadata">
          <h4>Analysis Period</h4>
          <p>
            {insights.governance_period.start} to {insights.governance_period.end}
            <br />
            <small>Regions Monitored: {insights.governance_period.regions_monitored}</small>
          </p>
        </section>
      )}
    </div>
  );
}

export default GovernanceInsights;
