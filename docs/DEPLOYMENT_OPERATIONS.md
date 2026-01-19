# AGIS Deployment & Operations Guide

## Quick Start (5 minutes)

### Prerequisites
- Python 3.8+
- Node.js 14+ (for frontend)
- Windows/Linux/Mac

### Step 1: Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Run Analytics & API Server
```bash
python flask_api.py
# Server starts on http://localhost:5000
```

### Step 3: Install & Run Frontend
```bash
cd ../frontend
npm install
npm start
# Dashboard opens on http://localhost:3000
```

### Step 4: Access Dashboard
- Open browser to `http://localhost:3000`
- Click through tabs to explore intelligence

---

## System Components

### Component 1: Analytics Engine (`agis_engine.py`)

**Responsibility**: Compute all analytics metrics

**Inputs**:
- `enrolment_data.csv`
- `demographic_updates.csv`
- `biometric_updates.csv`

**Outputs**:
- Silent failure scores
- Service resilience metrics
- Bottleneck analysis
- Anomaly classifications
- Governance insights

**Key Classes**:
```python
AGISAnalyticsEngine(enrolment_path, demographic_path, biometric_path)
    ├─ build_interaction_baselines()        # Compute expected values
    ├─ detect_silent_failures()             # Risk detection
    ├─ compute_service_resilience_intelligence()  # SRI calculation
    ├─ analyze_bottlenecks()                # Capacity analysis
    ├─ classify_anomalies()                 # Event classification
    └─ generate_governance_insights()       # Policy signals
```

**Running Standalone**:
```bash
cd backend
python agis_engine.py
```

### Component 2: API Server (`flask_api.py`)

**Responsibility**: Serve analytics as JSON APIs

**Startup**:
```bash
cd backend
python flask_api.py
```

**Endpoints**:

| Endpoint | Response |
|----------|----------|
| `GET /api/health` | Health check |
| `GET /api/silent-failures` | Region risk scores |
| `GET /api/service-resilience` | SRI metrics |
| `GET /api/bottlenecks` | Capacity analysis |
| `GET /api/anomalies` | Classified events |
| `GET /api/governance-insights` | Policy signals |
| `GET /api/dashboard-summary` | Executive snapshot |
| `GET /api/region/<region>` | Region details |

**Testing Endpoints**:
```bash
# Test health
curl http://localhost:5000/api/health

# Get dashboard summary
curl http://localhost:5000/api/dashboard-summary

# Get region details
curl http://localhost:5000/api/region/North-01
```

### Component 3: React Dashboard (`App.js`)

**Responsibility**: Visualize insights with professional UI

**Startup**:
```bash
cd frontend
npm start
```

**Tabs**:
1. **📊 Overview** - Key metrics, top risk regions
2. **🔴 Silent Failures** - Risk map with explanations
3. **💪 Resilience** - Recovery metrics and trends
4. **🚨 Bottlenecks** - Capacity constraints
5. **📋 Policy Insights** - Governance recommendations

**Components**:
```
App.js
├─ SilentFailureMap.js       (visualize risk)
├─ ResilienceTrends.js       (chart SRI metrics)
├─ BottleneckHeatmap.js      (capacity analysis)
└─ GovernanceInsights.js     (policy signals)
```

---

## Data Management

### Input Data Structure

All data should be CSV format with the following columns:

**enrolment_data.csv**:
```
date,region,state,enrolment_count,population_estimate,mobile_van_visits
2023-01-01,North-01,Delhi,1200,2500000,2
2023-01-01,North-02,Haryana,850,3100000,1
...
```

**demographic_updates.csv**:
```
date,region,gender,age_group,update_count,baseline_expectation
2023-01-01,North-01,Male,18-35,320,350
2023-01-01,North-01,Male,35-55,280,300
...
```

**biometric_updates.csv**:
```
date,region,biometric_type,update_attempts,update_success,failure_count,retry_count
2023-01-01,North-01,Fingerprint,450,425,25,15
2023-01-01,North-01,Iris,380,360,20,12
...
```

### Data Validation

Use the verification script:
```bash
python verify_setup.py
```

This checks:
- Python version compatibility
- Project structure
- Data file existence and validity
- Dependency installations
- Analytics engine functionality

---

## Production Deployment

### Option 1: Standalone Server

**Linux/Ubuntu Setup**:
```bash
# Install dependencies
sudo apt-get install python3-pip nodejs npm

# Clone/copy AGIS to server
cd /opt/agis

# Backend setup
cd backend
pip install -r requirements.txt
nohup python flask_api.py > flask.log 2>&1 &

# Frontend setup
cd ../frontend
npm install
npm run build
# Serve with nginx or Apache

# Monitor
tail -f backend/flask.log
```

### Option 2: Docker Deployment

**Dockerfile** (backend):
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY backend/requirements.txt .
RUN pip install -r requirements.txt

COPY backend/ .
COPY data/ ../data/

EXPOSE 5000
CMD ["python", "flask_api.py"]
```

**Build & Run**:
```bash
docker build -t agis-backend .
docker run -p 5000:5000 -v $(pwd)/data:/data agis-backend
```

### Option 3: Cloud Deployment (Azure)

**Azure App Service**:
1. Create App Service (Python 3.9, B1 tier minimum)
2. Deploy via GitHub Actions or Azure DevOps
3. Set environment variables for data path
4. Monitor via Application Insights

**Azure Static Web App** (frontend):
1. Deploy React dashboard build artifacts
2. Configure proxy to backend API
3. CORS headers configured on backend

---

## Monitoring & Maintenance

### Health Checks

```bash
# API health
curl http://localhost:5000/api/health

# Analytics check
curl http://localhost:5000/api/dashboard-summary | jq '.governance_status'

# Region check
curl http://localhost:5000/api/region/North-01 | jq '.silent_failure'
```

### Logs

**Backend Logs**:
```bash
# Flask API logs
tail -f backend/flask.log

# Python errors
grep ERROR backend/flask.log
```

**Frontend Logs**:
```bash
# Browser console (F12 > Console)
# Check for API connectivity errors
# Verify JSON parsing success
```

### Performance Metrics

**Backend**:
- Analytics run time: <30 seconds
- API response time: <100ms
- Memory usage: <200MB
- CPU usage: Spiky (during analytics run), <10% idle

**Frontend**:
- Initial load: <2 seconds
- Tab switching: <100ms
- API calls: Parallel batch (all 6 APIs together)

---

## Data Updates

### Monthly Data Refresh

**Process**:
1. New CSV files arrive for latest month
2. Place in `/data/raw/` (overwrite old files)
3. Restart Flask API server
4. Analytics re-run automatically on startup
5. Dashboard automatically refreshes with new data

**No database required** — all analytics computed on-demand from CSVs

### Data Retention

- Keep 12+ months of historical data for seasonal analysis
- Archive old data separately if space-constrained
- No data purging (all aggregated, no PII)

---

## Troubleshooting

### Issue: API Server Won't Start

**Symptoms**: `Address already in use` or connection refused

**Solution**:
```bash
# Check if port 5000 is in use
lsof -i :5000  # (Linux/Mac)
netstat -ano | findstr :5000  # (Windows)

# Kill existing process
kill -9 <PID>  # (Linux/Mac)
taskkill /PID <PID> /F  # (Windows)

# Restart Flask
python flask_api.py
```

### Issue: Dashboard Shows No Data

**Symptoms**: Empty cards, no graphs

**Solution**:
```bash
# Check API connectivity
curl http://localhost:5000/api/dashboard-summary

# Check browser console (F12)
# Look for CORS errors or 500 responses

# Verify backend is running
ps aux | grep flask_api

# Restart both backend and frontend
```

### Issue: Analytics Takes Too Long

**Symptoms**: Flask startup takes >1 minute

**Solution**:
- Reduce data (fewer regions, fewer months)
- Increase memory allocation
- Use faster disk (SSD vs. HDD)
- Profile with `python -m cProfile agis_engine.py`

### Issue: High Memory Usage

**Symptoms**: Process consuming >500MB

**Solution**:
- Reduce data size
- Lower analytics frequency (run daily instead of on-demand)
- Split analytics across regions (parallel processing)

---

## Scaling Considerations

### Current Capacity
- **Regions**: 12-36 (currently using 12)
- **Historical Data**: 6-24 months
- **Analytics Runtime**: <30 seconds
- **Concurrent Users**: 5-10

### Scaling Up

**For 50+ regions**:
```python
# Add parallel processing
from multiprocessing import Pool

regions = df['region'].unique()
with Pool(processes=4) as pool:
    results = pool.map(analyze_region, regions)
```

**For Real-Time Data**:
- Switch from CSV to database (PostgreSQL)
- Use streaming analytics (Apache Kafka)
- Cache results in Redis

**For 100+ Concurrent Users**:
- Load balance API across multiple instances
- Use CDN for frontend (Azure CDN, CloudFront)
- Add API rate limiting and authentication

---

## Security Considerations

### Current (Internal Government Network)
- No authentication required (internal deployment)
- No TLS (internal network assumed secure)
- No rate limiting
- No CORS restrictions (all origins allowed)

### For External/Internet Deployment
```python
# Add authentication
from flask_httpauth import HTTPBasicAuth

auth = HTTPBasicAuth()

@app.route('/api/silent-failures')
@auth.login_required
def silent_failures():
    return ...
```

```python
# Add rate limiting
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: 'api')

@app.route('/api/silent-failures')
@limiter.limit("100/hour")
def silent_failures():
    return ...
```

```python
# Enable CORS properly
from flask_cors import CORS

CORS(app, resources={
    r"/api/*": {
        "origins": ["https://governance.uidai.gov.in"],
        "methods": ["GET"],
        "allow_headers": ["Content-Type"]
    }
})
```

---

## Backup & Disaster Recovery

### Critical Data
- Source CSVs in `/data/raw/` (backup these!)
- No database to backup (state-less, computed on-demand)
- Configuration: Flask port (default 5000), React port (default 3000)

### Backup Strategy
```bash
# Automated daily backup
0 2 * * * tar -czf /backup/agis-$(date +%Y%m%d).tar.gz /opt/agis/data

# Keep 30 days of backups
find /backup -name "agis-*.tar.gz" -mtime +30 -delete
```

### Recovery Procedure
1. Restore data to `/data/raw/`
2. Restart Flask API
3. Backend automatically re-analyzes
4. Frontend accesses new insights

---

## Operations Checklist

### Daily
- [ ] Health check: `curl /api/health`
- [ ] Monitor error logs for anomalies
- [ ] Dashboard accessible and responsive

### Weekly
- [ ] Review new silent failure alerts
- [ ] Check service resilience trends
- [ ] Verify anomaly classifications accurate

### Monthly
- [ ] Data refresh (new month's CSV files)
- [ ] Full analytics run check
- [ ] Governance insights review
- [ ] Prepare governance signoff on major alerts

### Quarterly
- [ ] Performance audit
- [ ] Data quality assessment
- [ ] Stakeholder feedback collection
- [ ] Capacity planning review

---

## Support & Escalation

### Level 1: Self-Service
- Check documentation: `/docs/`
- Run verification script: `verify_setup.py`
- Review troubleshooting guide above

### Level 2: Analytics Team
- Validate data quality
- Check analytics engine
- Review classification logic

### Level 3: Infrastructure Team
- Server/network issues
- Database (if added)
- Deployment/scaling

### Level 4: Executive
- Policy decisions on alerts
- Resource allocation
- Governance interventions

---

## Version History & Updates

**v1.0 (Current)**
- 7-layer governance intelligence
- 6 API endpoints
- React dashboard
- Sample data included

**Future Roadmap**:
- Real-time data feeds (v1.1)
- Predictive failure models (v1.2)
- Regional benchmarking (v1.3)
- Multi-language support (v2.0)

---

## Contact & Support

**For deployment questions**: See `/docs/` or contact infrastructure team
**For analytics questions**: Review `/docs/AGIS_SYSTEM_DOCUMENTATION.md`
**For governance questions**: Escalate to UIDAI governance team

---

**AGIS v1.0 Deployment Guide** | Last Updated: January 2026
