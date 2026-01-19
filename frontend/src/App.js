import React, { useState, useEffect } from 'react';
import axios from 'axios';
import SilentFailureMap from './components/SilentFailureMap';
import ResilienceTrends from './components/ResilienceTrends';
import BottleneckHeatmap from './components/BottleneckHeatmap';
import GovernanceInsights from './components/GovernanceInsights';
import ForecastingAnalysis from './components/ForecastingAnalysis';
import './App.css';

function App() {
  const [dashboardData, setDashboardData] = useState(null);
  const [silentFailures, setSilentFailures] = useState([]);
  const [resilience, setResilience] = useState([]);
  const [bottlenecks, setBottlenecks] = useState([]);
  const [insights, setInsights] = useState(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState('overview');

  const API_BASE = 'http://localhost:5000/api';

  useEffect(() => {
    fetchAllData();
  }, []);

  const fetchAllData = async () => {
    try {
      setLoading(true);
      const [summary, sf, sri, bn, gi] = await Promise.all([
        axios.get(`${API_BASE}/dashboard-summary`),
        axios.get(`${API_BASE}/silent-failures`),
        axios.get(`${API_BASE}/service-resilience`),
        axios.get(`${API_BASE}/bottlenecks`),
        axios.get(`${API_BASE}/governance-insights`)
      ]);

      setDashboardData(summary.data);
      setSilentFailures(sf.data.regions);
      setResilience(sri.data.regions);
      setBottlenecks(bn.data.regions);
      setInsights(gi.data.insights);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching data:', error);
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading Aadhaar Governance Intelligence System...</div>;
  }

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>🏛️ Aadhaar Governance Intelligence System</h1>
          <p className="subtitle">Decision-Ready Governance Intelligence for Digital Public Infrastructure</p>
        </div>
        <div className="system-status">
          <span className={`status-badge ${dashboardData?.governance_status?.overall_health}`}>
            {dashboardData?.governance_status?.overall_health}
          </span>
          <span className="alert-count">
            ⚠️ {dashboardData?.governance_status?.critical_alerts || 0} Critical Alerts
          </span>
        </div>
      </header>

      <nav className="nav-tabs">
        <button 
          className={`tab ${activeTab === 'overview' ? 'active' : ''}`}
          onClick={() => setActiveTab('overview')}
        >
          📊 Overview
        </button>
        <button 
          className={`tab ${activeTab === 'silent-failures' ? 'active' : ''}`}
          onClick={() => setActiveTab('silent-failures')}
        >
          🔴 Silent Failures
        </button>
        <button 
          className={`tab ${activeTab === 'resilience' ? 'active' : ''}`}
          onClick={() => setActiveTab('resilience')}
        >
          💪 Resilience
        </button>
        <button 
          className={`tab ${activeTab === 'bottlenecks' ? 'active' : ''}`}
          onClick={() => setActiveTab('bottlenecks')}
        >
          🚨 Bottlenecks
        </button>
        <button 
          className={`tab ${activeTab === 'insights' ? 'active' : ''}`}
          onClick={() => setActiveTab('insights')}
        >
          📋 Policy Insights
        </button>
        <button 
          className={`tab ${activeTab === 'forecasting' ? 'active' : ''}`}
          onClick={() => setActiveTab('forecasting')}
        >
          📈 Forecasting
        </button>
      </nav>

      <main className="app-content">
        {/* OVERVIEW TAB */}
        {activeTab === 'overview' && (
          <div className="tab-content">
            <section className="overview-metrics">
              <div className="metric-card">
                <div className="metric-label">Silent Failure Risk</div>
                <div className="metric-value">
                  {dashboardData?.key_metrics?.silent_failure_avg?.toFixed(3) || 'N/A'}
                </div>
                <div className="metric-description">Average across regions</div>
              </div>

              <div className="metric-card">
                <div className="metric-label">Service Resilience</div>
                <div className="metric-value">
                  {dashboardData?.key_metrics?.sri_avg?.toFixed(3) || 'N/A'}
                </div>
                <div className="metric-description">SRI Score (lower is better)</div>
              </div>

              <div className="metric-card">
                <div className="metric-label">Bottleneck Index</div>
                <div className="metric-value">
                  {dashboardData?.key_metrics?.bottleneck_avg?.toFixed(3) || 'N/A'}
                </div>
                <div className="metric-description">Capacity stress level</div>
              </div>

              <div className="metric-card alert">
                <div className="metric-label">Critical Interventions</div>
                <div className="metric-value">
                  {dashboardData?.governance_status?.high_priority || 0}
                </div>
                <div className="metric-description">Regions requiring action</div>
              </div>
            </section>

            <section className="top-regions">
              <div className="region-group">
                <h3>🔴 Highest Risk Regions</h3>
                <table className="region-table">
                  <tbody>
                    {dashboardData?.top_risk_regions?.map((region, idx) => (
                      <tr key={idx} className="risk-high">
                        <td className="region-name">{region.region}</td>
                        <td className="region-score">{region.silent_failure_score}</td>
                        <td className="region-severity">{region.severity}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <div className="region-group">
                <h3>⚠️ Lowest Resilience Regions</h3>
                <table className="region-table">
                  <tbody>
                    {dashboardData?.resilience_concerns?.map((region, idx) => (
                      <tr key={idx} className="risk-medium">
                        <td className="region-name">{region.region}</td>
                        <td className="region-score">{region.sri_score}</td>
                        <td className="region-resilience">{region.resilience}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </div>
        )}

        {/* SILENT FAILURES TAB */}
        {activeTab === 'silent-failures' && (
          <div className="tab-content">
            <h2>Silent Failure Risk Assessment</h2>
            <p className="tab-description">
              Regions with low Aadhaar activity despite high expected dependency, treating absence of activity as a failure signal
            </p>
            <SilentFailureMap regions={silentFailures} />
          </div>
        )}

        {/* RESILIENCE TAB */}
        {activeTab === 'resilience' && (
          <div className="tab-content">
            <h2>Service Resilience Intelligence</h2>
            <p className="tab-description">
              Measures how fast Aadhaar services recover after stress, combining stress duration, recovery time, and recurrence frequency
            </p>
            <ResilienceTrends regions={resilience} />
          </div>
        )}

        {/* BOTTLENECKS TAB */}
        {activeTab === 'bottlenecks' && (
          <div className="tab-content">
            <h2>Capacity Bottleneck Analysis</h2>
            <p className="tab-description">
              Identifies processing delays, regional bottlenecks, and capacity constraints
            </p>
            <BottleneckHeatmap regions={bottlenecks} />
          </div>
        )}

        {/* POLICY INSIGHTS TAB */}
        {activeTab === 'insights' && (
          <div className="tab-content">
            <h2>Governance-Ready Policy Insights</h2>
            <p className="tab-description">
              Action-ready intelligence for policy makers and administrators
            </p>
            {insights && <GovernanceInsights insights={insights} />}
          </div>
        )}

        {/* FORECASTING TAB */}
        {activeTab === 'forecasting' && (
          <div className="tab-content">
            <h2>6-Month Aadhaar Metrics Forecasting</h2>
            <p className="tab-description">
              Advanced predictive analytics with 95% confidence intervals, comprehensive trend analysis,
              statistical summaries, and data quality metrics for strategic planning and resource allocation
            </p>
            <ForecastingAnalysis />
          </div>
        )}
      </main>

      <footer className="app-footer">
        <p>
          Aadhaar Governance Intelligence System (AGIS) v1.0 | 
          Designed for UIDAI policy and governance operations | 
          Last updated: {new Date().toLocaleString()}
        </p>
      </footer>
    </div>
  );
}

export default App;
