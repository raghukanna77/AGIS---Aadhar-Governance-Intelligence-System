# AGIS - Aadhaar Governance Intelligence System v1.0

**Complete Setup & Running Guide**

---

## 📋 Quick Overview

AGIS is a full-stack **Governance Intelligence System** that transforms Aadhaar data into decision-ready policy signals. It includes:

- **Backend**: Python analytics engine with 7-layer governance intelligence architecture
- **Frontend**: React dashboard with interactive visualizations
- **Data Layer**: Sample CSV data for 12 regions
- **API**: 8 REST endpoints for system integration
- **Documentation**: Comprehensive guides and architecture documentation

---

## ⚙️ System Requirements

### Minimum Requirements
- **Python**: 3.8 or higher
- **Node.js**: 14.0 or higher
- **npm**: 6.0 or higher
- **Git**: 2.0 or higher
- **RAM**: 4GB minimum
- **Disk Space**: 1GB free space

### Supported Operating Systems
- Windows (10, 11)
- macOS (10.15+)
- Linux (Ubuntu 18.04+, CentOS 7+)

### Recommended Development Tools
- VS Code or PyCharm (for backend development)
- VS Code or WebStorm (for frontend development)
- Postman (for API testing)

---

## 🚀 Quick Start (5 Minutes)

### Step 1: Clone or Navigate to Repository
```bash
# If cloning from GitHub
git clone https://github.com/raghukanna77/AGIS---Aadhar-Governance-Intelligence-System.git
cd AGIS---Aadhar-Governance-Intelligence-System

# Or if you already have the project
cd d:\uidai
```

### Step 2: Start Backend (Terminal 1)
```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Run Flask API server
python flask_api.py
```

**Expected Output:**
```
WARNING in app.run()
  Running on http://127.0.0.1:5000
  Press CTRL+C to quit
```

### Step 3: Start Frontend (Terminal 2)
```bash
# Navigate to frontend directory
cd frontend

# Install npm dependencies
npm install

# Start React development server
npm start
```

**Expected Output:**
```
Compiled successfully!
You can now view agis-dashboard in the browser.
Local: http://localhost:3000
```

### Step 4: Open Dashboard
- Open your web browser and navigate to: **http://localhost:3000**
- Dashboard will load with 5 tabs showing governance intelligence

---

## 📁 Project Structure

```
AGIS/
├── backend/                          # Python analytics engine
│   ├── agis_engine.py               # Core governance intelligence engine (700+ lines)
│   ├── api_exporter.py              # JSON API formatter
│   ├── flask_api.py                 # REST API server with 8 endpoints
│   ├── requirements.txt             # Python dependencies
│   └── forecasting/                 # ML forecasting module
│       ├── ml_models.py
│       ├── statistical_models.py
│       ├── hybrid_forecast.py
│       └── agis_forecasting_orchestrator.py
│
├── frontend/                         # React dashboard
│   ├── src/
│   │   ├── App.js                   # Main React component (5 tabs)
│   │   ├── App.css                  # Professional styling (800+ lines)
│   │   ├── index.js                 # React DOM entry point
│   │   └── components/
│   │       ├── SilentFailureMap.js
│   │       ├── ResilienceTrends.js
│   │       ├── BottleneckHeatmap.js
│   │       ├── GovernanceInsights.js
│   │       └── ForecastingAnalysis.js
│   ├── package.json                 # npm dependencies
│   └── public/index.html
│
├── data/                            # Sample governance data
│   └── raw/
│       ├── enrolment_data.csv       # 73 records, monthly enrolment by region
│       ├── demographic_updates.csv  # 96 records, demographic participation
│       └── biometric_updates.csv    # 60 records, biometric failures
│
├── docs/                            # Comprehensive documentation
│   ├── AGIS_SYSTEM_DOCUMENTATION.md        # 400+ line system guide
│   ├── INNOVATION_ARCHITECTURE.md          # 300+ line architecture details
│   ├── DEPLOYMENT_OPERATIONS.md            # 350+ line deployment guide
│   └── FORECASTING_SYSTEM_GUIDE.md
│
├── hackathon_report/                # Submission package
│   ├── AGIS_Hackathon_Report.html   # Interactive HTML report
│   ├── 01_enrolment_trends.png
│   ├── 02_regional_distribution.png
│   ├── 03_capacity_utilization.png
│   ├── 04_biometric_success_rates.png
│   ├── 05_regional_failures_pie.png
│   ├── 06_demographic_gap.png
│   ├── 07_resilience_trends.png
│   ├── 08_van_effectiveness.png
│   ├── 09_state_performance.png
│   └── 10_failure_types_pie.png
│
├── README.md                        # Project overview
├── PROJECT_COMPLETION_SUMMARY.md    # Detailed completion report
├── GETTING_STARTED.md              # This file
├── verify_setup.py                  # Setup verification script
├── generate_hackathon_report.py     # Report generation script
└── .gitignore                       # Git configuration
```

---

## 🔧 Detailed Installation & Setup

### Backend Installation

#### 1. Python Installation (if not already installed)
```bash
# Check if Python is installed
python --version

# If not installed, download from https://www.python.org/downloads/
# Download Python 3.8 or higher and follow installation wizard
```

#### 2. Navigate to Backend Directory
```bash
cd backend
```

#### 3. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

**Dependencies Installed:**
- pandas (1.3.5+) - Data manipulation
- numpy (1.21.0+) - Numerical computing
- scikit-learn (1.0.0+) - Machine learning
- statsmodels (0.13.0+) - Statistical modeling
- flask (2.0.0+) - Web framework
- flask-cors (3.0.0+) - CORS support
- matplotlib (3.4.0+) - Visualization
- requests (2.28.0+) - HTTP client

#### 5. Start Backend Server
```bash
python flask_api.py
```

**Verification:**
- API should be available at: http://localhost:5000
- Test health endpoint: `curl http://localhost:5000/api/health`

---

### Frontend Installation

#### 1. Check Node.js Installation
```bash
# Check if Node.js is installed
node --version

# Check if npm is installed
npm --version

# If not installed, download from https://nodejs.org/
# Download LTS version (14.0 or higher)
```

#### 2. Navigate to Frontend Directory
```bash
cd frontend
```

#### 3. Install npm Dependencies
```bash
npm install
```

**Installation may take 2-3 minutes**

**Main Dependencies Installed:**
- react (18.2.0+) - UI framework
- recharts (2.0.0+) - Charting library
- axios (1.3.0+) - HTTP client

#### 4. Start Frontend Development Server
```bash
npm start
```

**Verification:**
- Dashboard should open at: http://localhost:3000
- Page should display 5 tabs with governance data

---

## ✅ Verification & Testing

### Option 1: Using Verification Script
```bash
# From project root directory
python verify_setup.py
```

**Checks performed:**
- ✓ Python version check
- ✓ Required Python packages
- ✓ Backend server connectivity
- ✓ Frontend build status
- ✓ Data files existence
- ✓ API endpoints accessibility

### Option 2: Manual Verification

#### Test Backend APIs
```bash
# Terminal 3 - Test endpoints

# 1. Health Check
curl http://localhost:5000/api/health

# 2. Dashboard Summary
curl http://localhost:5000/api/dashboard-summary

# 3. Region Details
curl http://localhost:5000/api/region/North-01

# 4. Silent Failures
curl http://localhost:5000/api/silent-failures

# 5. Service Resilience
curl http://localhost:5000/api/service-resilience

# 6. Bottlenecks
curl http://localhost:5000/api/bottlenecks

# 7. Anomalies
curl http://localhost:5000/api/anomalies

# 8. Governance Insights
curl http://localhost:5000/api/governance-insights
```

#### Test Frontend
```bash
# Dashboard should be running at http://localhost:3000
# Verify all 5 tabs load data:
# - Overview Tab
# - Silent Failures Tab
# - Resilience Trends Tab
# - Bottleneck Heatmap Tab
# - Governance Insights Tab
```

---

## 📊 Dashboard Features

### 1. **Overview Tab**
- Executive summary metrics
- Total enrollments: 67,040
- Biometric success rate: 91.66%
- Demographic participation gap: 15.36%
- Regional statistics

### 2. **Silent Failures Tab**
- Regional silent failure risk scores
- Risk severity classification (CRITICAL/HIGH/MEDIUM/LOW)
- Risk factors enumeration
- Population dependency analysis

### 3. **Resilience Trends Tab**
- Service resilience intelligence (SRI) scores
- Resilience classification (EXCELLENT/GOOD/FAIR/POOR)
- Stress duration and recovery metrics
- Trend visualization over time

### 4. **Bottleneck Heatmap Tab**
- Capacity utilization percentage
- Processing delays detection
- Regional bottleneck identification
- Mobile van deployment recommendations

### 5. **Governance Insights Tab**
- Priority 1 (P1) - Critical governance alerts
- Priority 2 (P2) - Policy interventions
- Priority 3 (P3) - Capacity planning
- Priority 4 (P4) - Stakeholder engagement
- Root cause classification

---

## 🔌 REST API Endpoints

All endpoints return JSON. Base URL: `http://localhost:5000`

### 1. Health Check
```
GET /api/health
Response: {"status": "OK", "message": "AGIS system is operational"}
```

### 2. Dashboard Summary
```
GET /api/dashboard-summary
Response: Total enrollments, biometric stats, regional overview
```

### 3. Region Details
```
GET /api/region/<region-name>
Example: /api/region/North-01
Response: Complete analytics for a specific region
```

### 4. Silent Failures
```
GET /api/silent-failures
Response: All regions with silent failure scores and risk factors
```

### 5. Service Resilience
```
GET /api/service-resilience
Response: Resilience intelligence for all regions
```

### 6. Bottlenecks
```
GET /api/bottlenecks
Response: Capacity constraints and processing delays
```

### 7. Anomalies
```
GET /api/anomalies
Response: Statistical anomalies and root cause classification
```

### 8. Governance Insights
```
GET /api/governance-insights
Response: Policy-ready insights and recommendations
```

---

## 🐛 Troubleshooting

### Backend Issues

#### Problem: "ModuleNotFoundError: No module named 'pandas'"
```bash
# Solution: Install dependencies again
cd backend
pip install -r requirements.txt --upgrade
```

#### Problem: "Address already in use" on port 5000
```bash
# Solution: Kill process using port 5000

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>
```

#### Problem: Backend server starts but frontend can't connect
```bash
# Solution: Check CORS settings in flask_api.py
# Verify CORS is enabled: cors = CORS(app)
# Restart backend server
```

### Frontend Issues

#### Problem: "npm ERR! code EACCES"
```bash
# Solution: Fix npm permissions
npm config set prefix '/usr/local' -g

# Or reinstall Node.js
```

#### Problem: Port 3000 already in use
```bash
# Solution: Use different port
PORT=3001 npm start
```

#### Problem: "Compiled with warnings"
```bash
# Solution: This is normal for development
# Warnings don't affect functionality
# They will be fixed in production build
```

### Data Issues

#### Problem: CSV files not found
```bash
# Verify data files exist
ls data/raw/

# Should show:
# - enrolment_data.csv
# - demographic_updates.csv
# - biometric_updates.csv
```

#### Problem: Data appears empty in dashboard
```bash
# Solution: Restart backend server
# Server needs to reload data files
```

---

## 📈 Running Reports & Analysis

### Generate Hackathon Report
```bash
python generate_hackathon_report.py
```

**Output:**
- Creates 10 professional visualizations (PNG, 300 DPI)
- Generates interactive HTML report
- Saves to `hackathon_report/` directory

### Sample Report Files
- `01_enrolment_trends.png` - Monthly enrollment trends
- `02_regional_distribution.png` - Regional distribution
- `03_capacity_utilization.png` - Capacity analysis
- `04_biometric_success_rates.png` - Biometric success metrics
- `05_regional_failures_pie.png` - Failure distribution
- `06_demographic_gap.png` - Demographic participation gaps
- `07_resilience_trends.png` - Service resilience metrics
- `08_van_effectiveness.png` - Mobile van deployment efficiency
- `09_state_performance.png` - State-wise performance
- `10_failure_types_pie.png` - Failure type distribution
- `AGIS_Hackathon_Report.html` - Interactive HTML report

---

## 📚 Documentation Files

### Core Documentation
- **README.md** - Project overview
- **GETTING_STARTED.md** - This complete setup guide
- **PROJECT_COMPLETION_SUMMARY.md** - Full project completion report

### System Documentation
- **docs/AGIS_SYSTEM_DOCUMENTATION.md** - 400+ line comprehensive guide
- **docs/INNOVATION_ARCHITECTURE.md** - 300+ line architecture details
- **docs/DEPLOYMENT_OPERATIONS.md** - 350+ line deployment guide
- **docs/FORECASTING_SYSTEM_GUIDE.md** - ML forecasting documentation

### Hackathon Documentation
- **hackathon_report/README.md** - Submission package overview
- **hackathon_report/PRESENTATION_OUTLINE.md** - 16-slide presentation structure
- **hackathon_report/AGIS_Hackathon_Report.html** - Interactive report

---

## 🚀 Deployment Guide

### Development Environment (Current Setup)
```bash
# Backend: Flask development server
python flask_api.py

# Frontend: React development server
npm start
```

### Production Deployment

#### Backend Production
```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 flask_api:app
```

#### Frontend Production Build
```bash
# Create optimized production build
npm run build

# Output: `build/` directory with minified code
# Deploy `build/` folder to web server or CDN
```

### Docker Deployment (Optional)
```bash
# Build Docker image (requires Dockerfile)
docker build -t agis:latest .

# Run container
docker run -p 5000:5000 -p 3000:3000 agis:latest
```

---

## 🔄 Git Operations

### Push Changes to GitHub
```bash
# Add all changes
git add .

# Commit changes
git commit -m "Your commit message"

# Push to remote repository
git push origin master
```

### Pull Latest Changes
```bash
git pull origin master
```

### View Commit History
```bash
git log --oneline

# Show last 10 commits
git log --oneline -10
```

---

## 📞 Support & Resources

### Project Repository
**GitHub**: https://github.com/raghukanna77/AGIS---Aadhar-Governance-Intelligence-System

### Documentation
- Full System Architecture: `docs/INNOVATION_ARCHITECTURE.md`
- API Documentation: `docs/AGIS_SYSTEM_DOCUMENTATION.md`
- Deployment Guide: `docs/DEPLOYMENT_OPERATIONS.md`

### Data Files
- Enrollment Data: `data/raw/enrolment_data.csv`
- Demographic Data: `data/raw/demographic_updates.csv`
- Biometric Data: `data/raw/biometric_updates.csv`

### Development
- Backend Main File: `backend/agis_engine.py`
- Frontend Main File: `frontend/src/App.js`
- API Entry Point: `backend/flask_api.py`

---

## 🎯 Project Status

| Component | Status | Location |
|-----------|--------|----------|
| Backend Analytics Engine | ✅ Complete | `backend/agis_engine.py` |
| Flask REST API | ✅ Complete | `backend/flask_api.py` |
| React Dashboard | ✅ Complete | `frontend/src/App.js` |
| Sample Data | ✅ Complete | `data/raw/` |
| Documentation | ✅ Complete | `docs/` |
| Hackathon Report | ✅ Complete | `hackathon_report/` |
| API Endpoints (8/8) | ✅ Complete | `backend/flask_api.py` |

---

## 📋 Quick Commands Reference

```bash
# Backend Setup
cd backend && pip install -r requirements.txt && python flask_api.py

# Frontend Setup
cd frontend && npm install && npm start

# Verify Setup
python verify_setup.py

# Generate Reports
python generate_hackathon_report.py

# Git Operations
git add . && git commit -m "message" && git push origin master

# Stop Backend (Ctrl+C in terminal)
# Stop Frontend (Ctrl+C in terminal)
```

---

## ✨ Key Innovations

1. **Silent Failure Detection** - Detect invisible failures
2. **Service Resilience Intelligence** - Measure recovery speed
3. **Invisible Population Risk Mapping** - Detect demographic exclusion
4. **Bottleneck Analysis** - Identify capacity constraints
5. **Context-Aware Anomaly Classification** - Root cause analysis
6. **Governance Language** - Policy-maker ready outputs
7. **JSON API Export** - Government IT integration ready

---

## 📊 System Performance

- **Analytics Processing**: <30 seconds
- **API Response Time**: <100 milliseconds
- **Dashboard Load Time**: <2 seconds
- **Memory Usage**: ~500MB (backend + frontend)
- **Scalability**: Linear with region count

---

## 📝 Notes

- Dashboard updates in real-time when backend server is running
- API endpoints are CORS-enabled for cross-origin requests
- All data is aggregated (no personally identifiable information)
- System is stateless - computed on-demand from CSV data
- No database required

---

## 🎓 Learning Resources

- **React Documentation**: https://react.dev
- **Python Flask**: https://flask.palletsprojects.com
- **Pandas**: https://pandas.pydata.org/docs/
- **NumPy**: https://numpy.org/doc/
- **Scikit-learn**: https://scikit-learn.org/stable/documentation.html

---

## ✅ Verification Checklist

After setup, verify the following:

- [ ] Backend API running on http://localhost:5000
- [ ] Frontend dashboard running on http://localhost:3000
- [ ] All 5 dashboard tabs loading data
- [ ] `/api/health` endpoint returning status OK
- [ ] Data files present in `data/raw/`
- [ ] Documentation files accessible
- [ ] GitHub repository synced
- [ ] Verification script passing all checks

---

**Project Version**: AGIS v1.0  
**Last Updated**: January 19, 2026  
**Status**: ✅ Production Ready

For detailed information, refer to the full documentation in `docs/` folder.

---
