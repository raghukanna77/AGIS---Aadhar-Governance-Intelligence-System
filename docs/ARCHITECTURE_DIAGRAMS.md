# AGIS System Architecture & Data Flow

## Complete System Overview

```
╔════════════════════════════════════════════════════════════════════════════╗
║                                                                            ║
║   AADHAAR GOVERNANCE INTELLIGENCE SYSTEM (AGIS)                          ║
║   Decision-Ready Governance Intelligence for Digital Public Infrastructure║
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝

                        ┌──────────────────────┐
                        │   RAW DATA (CSV)     │
                        │                      │
                        │ ├─ Enrolment Data    │
                        │ ├─ Demographic Data  │
                        │ └─ Biometric Data    │
                        └──────────┬───────────┘
                                   │
                    ┌──────────────▼──────────────┐
                    │ ANALYTICS ENGINE (Python)   │
                    │                             │
                    │ 7 Intelligence Layers:      │
                    │ ├─ Data Quality            │
                    │ ├─ Baselines               │
                    │ ├─ Silent Failures    ⭐   │
                    │ ├─ Resilience (SRI)   ⭐   │
                    │ ├─ Bottlenecks        ⭐   │
                    │ ├─ Anomaly Classification  │
                    │ └─ Governance Insights ⭐   │
                    │                             │
                    └──────────┬──────────────────┘
                               │
                    ┌──────────▼─────────────┐
                    │   JSON API SERVER      │
                    │   (Flask)              │
                    │                        │
                    │ ├─ /silent-failures    │
                    │ ├─ /resilience         │
                    │ ├─ /bottlenecks        │
                    │ ├─ /anomalies          │
                    │ ├─ /governance-insights│
                    │ ├─ /dashboard-summary  │
                    │ └─ /region/<region>    │
                    └──────────┬─────────────┘
                               │
              ┌────────────────▼────────────────┐
              │   REACT DASHBOARD               │
              │                                 │
              │ Tab 1: Overview                │
              │ Tab 2: Silent Failures         │
              │ Tab 3: Resilience              │
              │ Tab 4: Bottlenecks             │
              │ Tab 5: Policy Insights         │
              │                                 │
              └────────────────┬────────────────┘
                               │
              ┌────────────────▼────────────────┐
              │   GOVERNANCE DECISIONS          │
              │                                 │
              │ • Deploy mobile vans            │
              │ • Launch awareness campaigns    │
              │ • Approve infrastructure invest │
              │ • Investigate policy barriers   │
              │ • Allocate resources            │
              │                                 │
              └────────────────────────────────┘
```

---

## Analytics Engine: 7 Intelligence Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                   LAYER 1: DATA QUALITY                         │
│                                                                 │
│ Input:  Raw CSV files                                           │
│ Output: Validation report, assumptions, limitations            │
│ Process: Check formats, missing values, date consistency       │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│               LAYER 2: BASELINE MODELING                        │
│                                                                 │
│ Input:  Historical enrolment, demographic, biometric data      │
│ Output: Expected values for each region and metric             │
│ Process: Historical averages, seasonal patterns, population    │
│          relative calculations                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│           LAYER 3: SILENT FAILURE DETECTION ⭐                  │
│                                                                 │
│ Input:  Baselines, current enrolment, demographic updates      │
│ Output: Silent Failure Score (0-1) per region                 │
│ Logic:  Activity_Drop + Unmet_Needs + Population_Dependency   │
│                                                                 │
│ Example: North-03 = 0.745 (CRITICAL)                          │
│ Meaning: 70% risk that service gap indicates governance issue  │
│                                                                 │
│ Governance Signal: "Region at high risk of silent failure"     │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│      LAYER 4: SERVICE RESILIENCE INTELLIGENCE (SRI) ⭐          │
│                                                                 │
│ Input:  Biometric failure rates over time                      │
│ Output: SRI Score (0-1), resilience classification             │
│ Metrics: Stress_Duration + Recovery_Time + Recurrence          │
│                                                                 │
│ Example: East-01 = 0.62 (POOR)                                │
│ Meaning: Infrastructure fragile, stresses frequently, slow     │
│          recovery                                              │
│                                                                 │
│ Governance Signal: "Infrastructure needs resilience upgrade"   │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│            LAYER 5: BOTTLENECK ANALYSIS ⭐                      │
│                                                                 │
│ Input:  Enrolment trends, van visits, capacity metrics         │
│ Output: Bottleneck Score (0-1), capacity recommendations       │
│ Process: Detect delays, compare capacity vs. demand            │
│                                                                 │
│ Example: West-02 = 0.58 (HIGH)                                │
│ Meaning: 78% capacity utilization, 2-month processing delays   │
│                                                                 │
│ Governance Signal: "Deploy additional mobile vans"             │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│         LAYER 6: ANOMALY CLASSIFICATION ⭐                      │
│                                                                 │
│ Input:  Time-series anomalies, biometric failures, outreach    │
│ Output: Classified events (POLICY/SYSTEM/SOCIAL/TRUST)         │
│ Logic:  Context-aware classification                           │
│                                                                 │
│ Example:                                                        │
│   Low enrolment + high failures     → SYSTEM_SHOCK (IT issue)  │
│   Low enrolment + no outreach       → POLICY_SHOCK (rules)     │
│   Low enrolment + active outreach   → SOCIAL_SHOCK (awareness) │
│   Unexpected drop + no changes      → TRUST_SHOCK (confidence) │
│                                                                 │
│ Governance Signal: "Root cause analysis guides response team"  │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│        LAYER 7: GOVERNANCE INSIGHT GENERATOR ⭐                 │
│                                                                 │
│ Input:  All previous layers' scores and classifications        │
│ Output: Policy signals, priority actions, explanations         │
│ Language: Administrative (NOT technical)                       │
│                                                                 │
│ Types of Signals:                                              │
│   P1 (Critical):    Immediate action required (governance      │
│                     review, incident response)                 │
│   P2 (High):        Action within 30-60 days (capacity         │
│                     augmentation, awareness campaign)          │
│   P3 (Medium):      Strategic planning (infrastructure         │
│                     investment, staffing)                      │
│   P4 (Ongoing):     Continuous engagement (monitoring,         │
│                     reporting)                                 │
│                                                                 │
│ Example Output:                                                 │
│   "North-03 shows silent failure (P1 Alert)"                  │
│   "East-01 needs infrastructure resilience upgrade (P3)"      │
│   "West-02 urgently needs additional mobile vans (P2)"        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
              ┌──────────────────────┐
              │   JSON API OUTPUT    │
              │  (8 Endpoints)       │
              └──────────────────────┘
```

---

## Data Flow: CSV → Analytics → Dashboard

```
STEP 1: DATA INGESTION
┌──────────────────────────────────────────────────────────────┐
│ CSV Files loaded into pandas DataFrames                      │
│                                                              │
│ enrolment_data.csv                                          │
│ ├─ date: Monthly period                                     │
│ ├─ region: Geographic identifier                            │
│ ├─ enrolment_count: New enrolments                          │
│ ├─ population_estimate: Service dependency proxy            │
│ └─ mobile_van_visits: Outreach intensity                    │
│                                                              │
│ demographic_updates.csv                                     │
│ ├─ date, region, gender, age_group                          │
│ ├─ update_count: Updates performed                          │
│ └─ baseline_expectation: Expected updates                   │
│                                                              │
│ biometric_updates.csv                                       │
│ ├─ date, region, biometric_type                             │
│ ├─ update_attempts, update_success                          │
│ ├─ failure_count, retry_count                               │
│ └─ Computed: failure_rate                                   │
└──────────────────────────────────────────────────────────────┘
                         │
STEP 2: ANALYTICS COMPUTATION
         │
    ┌────▼─────────────────────────────────────────────────┐
    │ For each region and metric:                          │
    │                                                      │
    │ 1. Baseline = historical average                    │
    │ 2. Gap = baseline - current                         │
    │ 3. Deviation = gap / baseline                       │
    │ 4. Risk = f(deviation, dependency, frequency)       │
    │                                                      │
    │ Results: DataFrame with all scores per region       │
    └────┬─────────────────────────────────────────────────┘
         │
STEP 3: JSON API EXPORT
         │
    ┌────▼──────────────────────────────────────────────────┐
    │ Convert DataFrames to JSON dictionaries               │
    │                                                       │
    │ Each API endpoint returns:                            │
    │  {                                                    │
    │    "api": "endpoint_name",                            │
    │    "timestamp": "ISO 8601",                           │
    │    "summary": {...global metrics...},                 │
    │    "regions": [{...region1...}, {...region2...}, ...] │
    │  }                                                    │
    │                                                       │
    └────┬──────────────────────────────────────────────────┘
         │
STEP 4: DASHBOARD VISUALIZATION
         │
    ┌────▼──────────────────────────────────────────────────┐
    │ React fetches JSON from all 6 APIs in parallel        │
    │                                                       │
    │ Components render:                                    │
    │  • Region Cards (color-coded by severity)            │
    │  • Bar Charts (score distributions)                   │
    │  • Line Charts (trends over time)                     │
    │  • Summary Tables (rankings)                          │
    │  • Text Alerts (policy signals)                       │
    │                                                       │
    │ User navigates 5 tabs to explore intelligence        │
    └────┬──────────────────────────────────────────────────┘
         │
STEP 5: GOVERNANCE DECISION
         │
         ▼
    ┌─────────────────────────────────────────────────┐
    │ Administrator reviews dashboard and signals     │
    │                                                 │
    │ Decisions:                                       │
    │  • Where to deploy resources                    │
    │  • What governance reviews to launch            │
    │  • Which regions need infrastructure investment│
    │  • How to design awareness campaigns            │
    │                                                 │
    └─────────────────────────────────────────────────┘
```

---

## Component Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                    REACT DASHBOARD                             │
│                    (Port 3000)                                 │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ┌─────────────┐ ┌──────────┐ ┌────────┐ ┌──────────┐         │
│  │   App.js    │ │ App.css  │ │ Axios  │ │ Recharts │         │
│  │ (Main)      │ │(Styling) │ │ (HTTP) │ │ (Charts) │         │
│  └──────┬──────┘ └──────────┘ └────────┘ └──────────┘         │
│         │                                                      │
│         ├─────────────────────────────────────┐               │
│         │                                     │               │
│  ┌──────▼──────────┐  ┌──────────────────┐   │               │
│  │ SilentFailure   │  │ Resilience       │   │               │
│  │ Map.js          │  │ Trends.js        │   │               │
│  │                 │  │                  │   │               │
│  │ • Risk cards    │  │ • SRI scores     │   │               │
│  │ • Bar chart     │  │ • Line chart     │   │               │
│  │ • Severity      │  │ • Metrics table  │   │               │
│  └──────────────────  └──────────────────┘   │               │
│                                               │               │
│  ┌──────────────────┐  ┌──────────────────┐  │               │
│  │ BottleneckHeatmap│  │ GovernanceInsights│  │               │
│  │ .js              │  │ .js              │  │               │
│  │                  │  │                  │  │               │
│  │ • Constraint     │  │ • Critical alerts│  │               │
│  │   cards          │  │ • Interventions  │  │               │
│  │ • Capacity %     │  │ • Capacity plan  │  │               │
│  │ • Utilization    │  │ • Engagement     │  │               │
│  │   table          │  │ • Resilience     │  │               │
│  └──────────────────┘  └──────────────────┘  │               │
│         │                                     │               │
│         └─────────────────────────────────────┘               │
│                     │                                         │
│         ┌───────────▼───────────┐                             │
│         │  API Calls (Parallel) │                             │
│         │                       │                             │
│         │ • silent-failures     │                             │
│         │ • resilience          │                             │
│         │ • bottlenecks         │                             │
│         │ • anomalies           │                             │
│         │ • governance-insights │                             │
│         │ • dashboard-summary   │                             │
│         └───────────┬───────────┘                             │
│                     │                                         │
└─────────────────────┼─────────────────────────────────────────┘
                      │
                      │ HTTP GET requests (JSON)
                      │
┌─────────────────────▼─────────────────────────────────────────┐
│                    FLASK API SERVER                           │
│                    (Port 5000)                                │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  flask_api.py                                        │   │
│  │  ├─ Initialize AGISAnalyticsEngine                   │   │
│  │  ├─ Run all 7 analytics layers                       │   │
│  │  └─ Serve computed results as JSON                   │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Endpoints:                                          │   │
│  │  • GET /api/health                                   │   │
│  │  • GET /api/silent-failures                          │   │
│  │  • GET /api/service-resilience                       │   │
│  │  • GET /api/bottlenecks                              │   │
│  │  • GET /api/anomalies                                │   │
│  │  • GET /api/governance-insights                      │   │
│  │  • GET /api/dashboard-summary                        │   │
│  │  • GET /api/region/<region>                          │   │
│  └──────────────────────────────────────────────────────┘   │
│                          │                                   │
└──────────────────────────┼───────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────┐
│                ANALYTICS ENGINE (Python)                     │
│                   agis_engine.py                             │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ AGISAnalyticsEngine Class                            │   │
│  │                                                      │   │
│  │ __init__(enrol_path, demo_path, bio_path)           │   │
│  │   └─ Load CSVs into DataFrames                       │   │
│  │                                                      │   │
│  │ build_interaction_baselines()                        │   │
│  │   └─ Compute expected values per region              │   │
│  │                                                      │   │
│  │ detect_silent_failures()                             │   │
│  │   └─ Compute silent failure scores                   │   │
│  │                                                      │   │
│  │ compute_service_resilience_intelligence()            │   │
│  │   └─ Compute SRI scores                              │   │
│  │                                                      │   │
│  │ analyze_bottlenecks()                                │   │
│  │   └─ Compute bottleneck scores                       │   │
│  │                                                      │   │
│  │ classify_anomalies()                                 │   │
│  │   └─ Classify anomalies by type                      │   │
│  │                                                      │   │
│  │ generate_governance_insights()                       │   │
│  │   └─ Generate policy signals                         │   │
│  │                                                      │   │
│  └──────────────────────────────────────────────────────┘   │
│                          │                                   │
└──────────────────────────┼───────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────┐
│                     DATA LAYER                               │
│                    CSV Files                                 │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  enrolment_data.csv      demographic_updates.csv            │
│  [date,region,state,     [date,region,gender,               │
│   enrolment_count,        age_group,update_count,            │
│   population,             baseline_expectation]              │
│   mobile_van_visits]                                         │
│                                                              │
│  biometric_updates.csv                                       │
│  [date,region,biometric_type,                                │
│   update_attempts,update_success,                            │
│   failure_count,retry_count]                                 │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

---

## Scoring & Classification Logic

```
┌──────────────────────────────────────────────────────────────┐
│         SILENT FAILURE SCORE CALCULATION                     │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ Silent_Failure_Score =                                       │
│     0.40 × (Activity_Drop_Ratio) +                           │
│     0.30 × (Demographic_Update_Gap) +                        │
│     0.30 × (Population_Dependency_Factor)                    │
│                                                              │
│ Where:                                                       │
│   Activity_Drop_Ratio = (baseline - current) / baseline     │
│   Demographic_Gap = (expected - actual) / expected          │
│   Pop_Dependency = population / 5M (capped at 1)            │
│                                                              │
│ Interpretation:                                              │
│   0.0-0.2 → LOW risk                                         │
│   0.2-0.4 → MEDIUM risk                                      │
│   0.4-0.6 → HIGH risk                                        │
│   0.6-1.0 → CRITICAL risk                                    │
│                                                              │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│     SERVICE RESILIENCE INTELLIGENCE (SRI) CALCULATION        │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ SRI_Score =                                                  │
│     0.35 × (Stress_Duration_Ratio) +                         │
│     0.40 × (1 - Recovery_Speed) +                            │
│     0.25 × (Stress_Recurrence)                               │
│                                                              │
│ Where:                                                       │
│   Stress_Duration = months with elevated failures            │
│   Recovery_Speed = recovery_months / total_months            │
│   Recurrence = stress_events / 3 (capped at 1)              │
│                                                              │
│ Interpretation:                                              │
│   < 0.2  → EXCELLENT (resilient)                             │
│   0.2-0.4 → GOOD (manageable)                                │
│   0.4-0.6 → FAIR (concerning)                                │
│   > 0.6  → POOR (at risk)                                    │
│                                                              │
└──────────────────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────────────────┐
│       ANOMALY TYPE CLASSIFICATION LOGIC                      │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│ IF biometric_failure_rate > threshold                        │
│   → Type = SYSTEM_SHOCK (technical infrastructure)           │
│      Action: IT incident response                            │
│                                                              │
│ ELSE IF enrolment_low AND mobile_van_visits = 0              │
│   → Type = POLICY_SHOCK (policy/regulatory barrier)          │
│      Action: Governance review, policy analysis              │
│                                                              │
│ ELSE IF enrolment_low AND mobile_van_visits > 0              │
│   → Type = SOCIAL_SHOCK (awareness/adoption issue)           │
│      Action: Awareness campaign, engagement program          │
│                                                              │
│ ELSE                                                         │
│   → Type = TRUST_SHOCK (confidence/acceptance issue)         │
│      Action: Trust recovery, transparency initiative         │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

---

## State & Data Flow

```
┌─────────────────┐
│   User Opens    │
│   Dashboard     │
│   (localhost:3  │
│   000)          │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────┐
│ React App Initializes           │
│ (App.js mounted)                │
└────────┬────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ Parallel API Calls               │
│ (All 6 endpoints fetch data)     │
│                                  │
│ axios.get(/api/dashboard-summary)│
│ axios.get(/api/silent-failures)  │
│ axios.get(/api/resilience)       │
│ axios.get(/api/bottlenecks)      │
│ axios.get(/api/anomalies)        │
│ axios.get(/api/governance-insights)
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ Flask API Receives Requests      │
│ (flask_api.py listening:5000)    │
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ Engine Queries DataFrames        │
│ (Analytics already computed at   │
│  server startup, now just        │
│  returning cached results)       │
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ Flask Returns JSON               │
│ 200 OK with data                 │
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ React Receives JSON              │
│ Updates component state          │
│ (setState/hooks)                 │
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ Components Render                │
│ • Overview tab loads metrics     │
│ • Region cards populated         │
│ • Charts render with data        │
│ • Tables display rankings        │
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ User Sees Dashboard              │
│ (fully loaded)                   │
└────────┬───────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│ User Navigates Tabs              │
│ or clicks region cards           │
│ (no new API calls, already have  │
│ data in state)                   │
└──────────────────────────────────┘
```

---

## Error Handling & Recovery

```
┌──────────────────────────────────────┐
│ Potential Issues & Recovery          │
├──────────────────────────────────────┤
│                                      │
│ CSV FILE MISSING                     │
│ ├─ Flask startup fails               │
│ └─ Error message in logs             │
│                                      │
│ INVALID DATA IN CSV                  │
│ ├─ Data quality report generated     │
│ ├─ Warnings logged                   │
│ └─ Analytics continue with NaN       │
│                                      │
│ API SERVER DOWN                      │
│ ├─ Dashboard shows loading state     │
│ └─ User sees "Error fetching data"   │
│                                      │
│ DATABASE ISSUES (if added later)     │
│ ├─ Try database query                │
│ ├─ Fall back to CSV if fails         │
│ └─ Log error for ops team            │
│                                      │
│ NETWORK ISSUES                       │
│ ├─ Axios catches error               │
│ ├─ User sees specific error message  │
│ └─ Retry button available            │
│                                      │
│ OUT OF MEMORY                        │
│ ├─ Reduce data size                  │
│ ├─ Implement chunked processing      │
│ └─ Increase server memory            │
│                                      │
└──────────────────────────────────────┘
```

---

## Performance Characteristics

```
┌──────────────────────────────────────┐
│ Performance Metrics                  │
├──────────────────────────────────────┤
│                                      │
│ Backend Analytics Run                │
│ ├─ Data Load: <1 second              │
│ ├─ Baseline Calc: <5 seconds         │
│ ├─ Layer 3-7 Computing: <20 seconds  │
│ └─ Total Startup: ~30 seconds        │
│                                      │
│ API Response Time                    │
│ ├─ Cold start (first request): <100ms│
│ ├─ Warm (subsequent): <10ms          │
│ └─ Network overhead: ~50ms           │
│                                      │
│ Frontend Load                        │
│ ├─ Initial page load: <2 seconds     │
│ ├─ API parallel calls: <500ms        │
│ ├─ Dashboard render: <300ms          │
│ └─ Tab switch (cached): <50ms        │
│                                      │
│ Memory Usage                         │
│ ├─ Flask API: 150-200 MB             │
│ ├─ React Dashboard: 50 MB            │
│ ├─ Data (12 regions): <5 MB          │
│ └─ Total: <300 MB                    │
│                                      │
│ Scalability                          │
│ ├─ Per 10 additional regions: +30s   │
│ ├─ Per 12 months more history: +10s  │
│ ├─ Per 1000 concurrent users: need   │
│     load balancer, caching layer     │
│                                      │
└──────────────────────────────────────┘
```

---

**AGIS System Architecture v1.0** | Comprehensive design for governance intelligence
