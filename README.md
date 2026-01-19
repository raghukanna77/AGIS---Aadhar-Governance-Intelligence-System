# AGIS - Aadhaar Governance Intelligence System

> **Decision-Ready Governance Intelligence for Digital Public Infrastructure**

## What is AGIS?

AGIS is NOT a traditional analytics tool. It's a **Governance Intelligence & Control Framework** that converts Aadhaar enrolment and biometric data into **actionable policy signals**.

### Core Capability: Convert Data → Governance Decisions

```
Silent Failures → Policy Intervention
Service Stress → Infrastructure Planning
Bottlenecks → Capacity Allocation
Anomalies → Root Cause Investigation
```

## Key Innovations

✅ **Silent Failure Detection** - Find low activity despite high population dependency
✅ **Service Resilience Intelligence** - Measure infrastructure recovery speed, not just stress
✅ **Invisible Population Mapping** - Identify systematically underserved demographic groups  
✅ **Context-Aware Anomalies** - Classify disruptions (policy, system, social, or trust shocks)
✅ **Governance-Ready Insights** - All outputs use administrative language, not technical jargon
✅ **Multi-Dimensional Export** - Complete JSON API for government IT integration

## Project Structure

```
d:\uidai\
├── backend/                          # Python Analytics Engine
│   ├── agis_engine.py               # Core analytics (7 innovation layers)
│   ├── api_exporter.py              # JSON API formatter
│   ├── flask_api.py                 # REST API server
│   └── requirements.txt              # Python dependencies
│
├── frontend/                         # React Dashboard
│   ├── src/
│   │   ├── App.js                   # Main dashboard component
│   │   ├── App.css                  # Professional styling
│   │   └── components/
│   │       ├── SilentFailureMap.js  # Risk visualization
│   │       ├── ResilienceTrends.js  # SRI metrics
│   │       ├── BottleneckHeatmap.js # Capacity analysis
│   │       └── GovernanceInsights.js # Policy signals
│   └── package.json
│
├── data/
│   └── raw/
│       ├── enrolment_data.csv
│       ├── demographic_updates.csv
│       └── biometric_updates.csv
│
└── docs/
    └── AGIS_SYSTEM_DOCUMENTATION.md
```

## Quick Start

### 1. Backend Setup (Python)

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run analytics
python agis_engine.py

# Start API server (separate terminal)
python flask_api.py
# API runs on http://localhost:5000
```

**API Endpoints**:
- `GET /api/silent-failures` - Region risk scores
- `GET /api/service-resilience` - Infrastructure resilience  
- `GET /api/bottlenecks` - Capacity constraints
- `GET /api/anomalies` - Service disruption events
- `GET /api/governance-insights` - Policy signals
- `GET /api/dashboard-summary` - Executive snapshot

### 2. Frontend Setup (React)

```bash
cd frontend

# Install dependencies
npm install

# Start dashboard (port 3000)
npm start
```

**Tabs**:
1. 📊 **Overview** - Key metrics
2. 🔴 **Silent Failures** - Risk assessment  
3. 💪 **Resilience** - Recovery metrics
4. 🚨 **Bottlenecks** - Capacity issues
5. 📋 **Policy Insights** - Action items

## Sample Governance Signals

### 🚨 CRITICAL ALERT
```
Region: North-03
Silent Failure Score: 0.745
Enrolment Gap: -240/month vs. baseline

→ ACTION: Launch governance review, investigate policy/awareness barriers
```

### ⚠️ RESILIENCE CONCERN
```
Region: East-01
SRI Score: 0.62 (Poor)
Recovery Time: 2 months after stress

→ ACTION: Infrastructure upgrade required, increase redundancy
```

### 📊 BOTTLENECK SIGNAL
```
Region: West-02
Capacity: 78% utilized, 2-month processing delays

→ ACTION: Deploy additional mobile vans, staff augmentation
```

## 7 Core Analytics Layers

| Layer | Purpose | Output |
|-------|---------|--------|
| **1. Data Quality** | Validate & standardize inputs | Quality report, assumptions |
| **2. Baseline Modeling** | Define "normal" expectations | Historical averages + seasonal patterns |
| **3. Silent Failures** | Detect low activity despite high dependency | Risk scores per region (0-1) |
| **4. Service Resilience** | Measure infrastructure recovery speed | SRI scores, resilience classification |
| **5. Bottlenecks** | Identify processing delays & constraints | Bottleneck severity, capacity recommendations |
| **6. Anomaly Classification** | Root cause analysis of disruptions | Event classification (Policy/System/Social/Trust) |
| **7. Governance Insights** | Convert to policy-ready signals | Alerts, interventions, recommendations |

## Key Metrics

### Silent Failure Score
- **0.0-0.2**: Low Risk (GREEN)
- **0.2-0.4**: Medium Risk (YELLOW)
- **0.4-0.6**: High Risk (ORANGE)
- **0.6-1.0**: Critical Risk (RED)

### Service Resilience Score (SRI)
- **< 0.2**: EXCELLENT (Quick recovery)
- **0.2-0.4**: GOOD (Manageable stress)
- **0.4-0.6**: FAIR (Prolonged stress)
- **> 0.6**: POOR (Stability at risk)

### Bottleneck Score
- **0.0-0.2**: Low Constraint
- **0.2-0.4**: Moderate Constraint
- **0.4-0.6**: High Constraint
- **0.6-1.0**: Critical Constraint

## Data Requirements

### Input Datasets (CSV)
1. **enrolment_data.csv** - Date, region, enrolment counts, van visits
2. **demographic_updates.csv** - Gender/age groups, update frequency
3. **biometric_updates.csv** - Biometric types, retry counts, failures

**Note**: All data is aggregated (no personal identifiers)

### Data Characteristics
- Monthly granularity
- 12+ regions for meaningful analysis
- 6+ months of historical data recommended
- Consistent region identifiers across datasets

## Architecture

```
Data (CSV)
    ↓
Python Analytics Engine
    ├─ Data Quality Assessment
    ├─ Baseline Modeling
    ├─ Silent Failure Detection
    ├─ Service Resilience Calculation
    ├─ Bottleneck Analysis
    ├─ Anomaly Classification
    └─ Governance Insight Generation
    ↓
Flask JSON API (Port 5000)
    ├─ /api/silent-failures
    ├─ /api/service-resilience
    ├─ /api/bottlenecks
    ├─ /api/anomalies
    ├─ /api/governance-insights
    └─ /api/dashboard-summary
    ↓
React Dashboard (Port 3000)
    ├─ Overview Tab
    ├─ Silent Failure Map
    ├─ Resilience Trends
    ├─ Bottleneck Heatmap
    └─ Policy Insights Cards
```

## Real-World Governance Use Cases

### 1. Identifying Service Gaps
**Problem**: Low Aadhaar participation in Region X
**AGIS Signal**: Silent Failure Score 0.7 + Invisible Population gaps detected
**Action**: Deploy mobile vans, launch awareness campaign, investigate policy barriers

### 2. Infrastructure Planning
**Problem**: Should we invest in Region Y infrastructure?
**AGIS Signal**: SRI Score 0.65 + Frequent stress events + Long recovery times
**Action**: Approve capital expenditure for redundancy, auto-scaling policies

### 3. Capacity Allocation
**Problem**: Where should we deploy limited mobile vans?
**AGIS Signal**: Bottleneck Score 0.68 in Region Z, 78% capacity utilization
**Action**: Prioritize Region Z for van deployment, increase visit frequency

### 4. Incident Response
**Problem**: Why did Aadhaar participation suddenly drop?
**AGIS Signal**: Anomaly classified as SOCIAL_SHOCK, no biometric failures
**Action**: Investigate awareness/trust issues, not technical failures

## Success Metrics

| Metric | Target | Timeline |
|--------|--------|----------|
| Alert detection latency | < 1 month | Pilot |
| Governance action rate on HIGH priority | 70%+ | 6 months |
| Service participation equity | < 10% regional gap | 12 months |
| Infrastructure resilience improvement | 10%+ | 12 months |

## Technology Stack

**Backend**:
- Python 3.8+
- Pandas, NumPy (data processing)
- Scikit-learn (Isolation Forest, Z-score)
- Statsmodels (trend analysis)
- Flask (REST API)

**Frontend**:
- React 18+ (UI)
- Recharts (visualizations)
- Axios (API calls)
- CSS3 (styling)

**Deployment**:
- Python backend: Any Linux/Windows server
- React frontend: Any web server or CDN
- Data: CSV files in `/data/raw/`

## Troubleshooting

### Backend fails to start
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Check data files exist
ls ../data/raw/
```

### API not responding
```bash
# Verify Flask is running
curl http://localhost:5000/api/health

# Check CORS is enabled
# (Should see "operational" response)
```

### Frontend shows no data
```bash
# Verify API is accessible
curl http://localhost:5000/api/dashboard-summary

# Check React console for errors (F12 > Console)

# Ensure backend is running before frontend
```

## For UIDAI Implementation

### Recommended Phasing

**Phase 1 (Months 1-3)**: Pilot
- Deploy for 2-3 representative regions
- Validate accuracy with on-ground teams
- Gather feedback, refine classifiers

**Phase 2 (Months 4-6)**: Expansion
- Roll out to all regions
- Integrate with incident management
- Connect to mobile van scheduling

**Phase 3 (Months 7-12)**: Integration
- Real-time data feeds (daily)
- API integration with operational dashboards
- Automated escalation to coordinators

**Phase 4 (Ongoing)**: Enhancement
- Add weather/climate data
- Incorporate social media sentiment
- Predictive failure models
- Regional benchmarking

## Documentation

- **Full Documentation**: See `/docs/AGIS_SYSTEM_DOCUMENTATION.md`
- **API Reference**: Run `python flask_api.py` and visit `http://localhost:5000/api/health`
- **Code Comments**: All analytics code heavily documented with explanations

## Innovation Summary

| Innovation | Impact | Adoption |
|-----------|--------|----------|
| Silent Failures | Detect governance gaps before crisis | CRITICAL |
| SRI Metrics | Infrastructure resilience accountability | HIGH |
| Bottleneck Detection | Capacity planning optimization | HIGH |
| Anomaly Classification | Rapid incident response | MEDIUM |
| Governance Language | Policy maker adoption | CRITICAL |

---

**AGIS v1.0** | Designed for UIDAI & Digital Public Infrastructure Governance
**NOT a traditional analytics system — A Governance Intelligence Framework**

For questions: See full documentation or run the system
