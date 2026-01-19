# Forecasting Frontend - Visual Guide & User Experience

## Dashboard Navigation

```
┌─────────────────────────────────────────────────────────────┐
│  🏛️ Aadhaar Governance Intelligence System                 │
│     Decision-Ready Governance Intelligence for DPI          │
│                                    [Overall Health] [Alerts] │
└─────────────────────────────────────────────────────────────┘

┌─ Navigation Tabs ──────────────────────────────────────────┐
│ 📊 Overview │ 🔴 Silent │ 💪 Resilience │ 🚨 Bottlenecks │ │
│ Failures    │           │                │                  │
│ 📋 Policy   │ 📈 FORECASTING (NEW)                          │
│ Insights    │                                              │
└────────────────────────────────────────────────────────────┘
```

## Forecasting Tab Content - Visual Layout

### Section 1: Header
```
╔════════════════════════════════════════════════════════════╗
║  Forecasting Model: Hybrid Statistical + ML (70/30)       ║
║  Policy-grade 6-month forecast with confidence bands...   ║
╚════════════════════════════════════════════════════════════╝
```

### Section 2: Metric Selector
```
Select Metric to Forecast:

[  Enrolment   ] [  Demographic  ] [  Silent    ] [  Capacity ]
                                     Failures

Selected: Enrolment (highlighted in purple)
Info: New Aadhaar enrollments expected in next 6 months
```

### Section 3: Forecast Chart
```
┌──────────────────────────────────────────────────────────┐
│ 6-Month Forecast with Confidence Bands                   │
│ Confidence Level: 95%                                    │
│                                                          │
│  13000 │                                                │
│        │     /‾‾‾‾\                                   │
│  12000 │    /      \                                  │
│        │   /  ━━━  \  ← Upper Bound (95%)            │
│  11000 │  /         \                                │
│        │ /     ┌─────\                              │
│  10000 │/  ━━━━┤STAT │ ━━━ ← Forecast              │
│        │\      │FORE │                             │
│   9000 │ \     └─────/                            │
│        │  \         /                              │
│   8000 │   \  ━━━  /  ← Lower Bound (95%)         │
│        │    \    /                                 │
│   7000 │     \__/       ─ ─ ─ ← Actual Reference  │
│        │                                           │
│        └──────────────────────────────────────────│
│       Month  Month  Month  Month  Month  Month
│        +1    +2     +3     +4     +5     +6
│                                                   │
│ [Legend items with colors]                      │
└──────────────────────────────────────────────────────────┘
```

### Section 4: Detailed Forecast Table
```
┌──────────────────────────────────────────────────────────┐
│ Detailed Forecast Values                                │
├──────────────────────────────────────────────────────────┤
│ Period   │ Statistical │ ML Corr │ Final  │ Lower │Upper │
│          │ Forecast    │         │Forecast│Bound  │Bound │
├──────────────────────────────────────────────────────────┤
│ Month+1  │  10,278    │  -920   │ 6,919  │ 5,571 │8,267 │
│ Month+2  │  10,084    │  -919   │ 6,783  │ 4,876 │8,690 │
│ Month+3  │  10,123    │  -912   │ 6,813  │ 4,477 │9,148 │
│ Month+4  │  10,115    │  -912   │ 6,807  │ 4,110 │9,504 │
│ Month+5  │  10,508    │  -912   │ 7,082  │ 4,067 │10,097│
│ Month+6  │  11,238    │  -912   │ 7,809  │ 4,773 │10,844│
│                                                         │
│ Color coding:                                         │
│   Statistical (blue) | ML (purple) | Final (green)    │
│   Bounds (orange/red)                                 │
└──────────────────────────────────────────────────────────┘
```

### Section 5: Model Methodology
```
┌────────────────┐                ┌────────────────┐
│ Statistical    │                │ Machine        │
│ Methods (70%)  │                │ Learning (30%) │
├────────────────┤                ├────────────────┤
│ [S] Moving     │                │ [M] XGBoost    │
│     Average    │                │     Residual   │
│                │                │     Learning   │
│ [S] Exponential│                │                │
│     Smoothing  │                │ [M] Feature    │
│                │                │     Engineering│
│ [S] Holt-      │                │                │
│     Winters    │                │ [M] Adaptive   │
│                │                │     Learning   │
│ [S] STL        │                │                │
│     Decomp.    │                │ [M] Residual   │
│                │                │     Correction │
└────────────────┘                └────────────────┘

Proven time-series     Machine learning enhances
techniques providing   predictions by learning
explainable baselines  non-linear patterns
```

### Section 6: Forecast Insights
```
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Strengths    │  │ Limitations  │  │Recommendations│
├──────────────┤  ├──────────────┤  ├──────────────┤
│ • 70% stat   │  │ • Cannot     │  │ • Use as     │
│   ensures    │  │   predict    │  │   planning   │
│   auditabil. │  │   policy     │  │   baseline   │
│              │  │   changes    │  │              │
│ • Captures   │  │              │  │ • Monitor    │
│   seasonal   │  │ • Assumes    │  │   actual vs  │
│   patterns   │  │   normal ops │  │   forecast   │
│              │  │              │  │              │
│ • ML learns  │  │ • Needs good │  │ • Retrain    │
│   trends     │  │   data       │  │   monthly    │
│              │  │              │  │              │
│ • Explainable│  │ • Limited by │  │ • Alert if   │
│   to offic.  │  │   36 months  │  │   >10% diff  │
│              │  │              │  │              │
│ • Confidence │  │ • External   │  │ • Adjust     │
│   bands show │  │   shocks     │  │   weights if │
│   uncertainty│  │   unpredable │  │   biased     │
└──────────────┘  └──────────────┘  └──────────────┘
```

### Section 7: Data Quality Metrics
```
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Mean Absolute│  │Forecast      │  │Model         │  │Sample        │
│ Error (MAE)  │  │Confidence    │  │Accuracy      │  │Size          │
├──────────────┤  ├──────────────┤  ├──────────────┤  ├──────────────┤
│    2,346     │  │     95%      │  │    99.76%    │  │    36        │
│ Lower is     │  │ Statistical  │  │ MAPE-based   │  │ Months of    │
│ better       │  │ guarantee    │  │ accuracy     │  │ history used │
└──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘
```

### Section 8: Footer Note
```
┌──────────────────────────────────────────────────────────┐
│ NOTE: This forecast combines 70% statistical methods     │
│ (auditable, proven) with 30% machine learning            │
│ (data-driven, adaptive). All components are explainable  │
│ and suitable for government decision-making.             │
│                                                          │
│ See agis_forecast_report.txt for detailed technical     │
│ documentation.                                           │
└──────────────────────────────────────────────────────────┘
```

## User Interaction Flow

### Workflow 1: View Default Forecast
```
User Opens Dashboard
         │
         ▼
Clicks "Forecasting" Tab
         │
         ▼
Component Loads (shows loading state)
         │
         ▼
API Fetches /api/forecast/summary
         │
         ▼
Default metric (Enrolment) displayed:
  • Chart shows forecast with bands
  • Table shows 6 months of values
  • Methodology cards explain methods
  • Insights show strengths/limitations
  • Quality metrics displayed
         │
         ▼
User sees complete forecast analysis
```

### Workflow 2: Compare Different Metrics
```
User Clicks "Demographic" Button
         │
         ▼
Button highlights (purple background)
         │
         ▼
Description updates: "Demographic updates forecast..."
         │
         ▼
Chart data reloads
         │
         ▼
New metric forecast displays:
  • Chart shows demographic data
  • Table updates with demographic values
  • Insights remain (general)
  • Quality metrics update
```

### Workflow 3: Explore Chart Details
```
User Hovers Over Chart Line
         │
         ▼
Tooltip Appears showing:
  • Period (Month+1)
  • Forecast value
  • Confidence bounds
  • Actual reference
         │
         ▼
User moves mouse
         │
         ▼
Tooltip follows cursor
```

### Workflow 4: Review Methodology
```
User Scrolls to Methodology Section
         │
         ▼
Sees two cards:
  Left (Statistical):
    - 4 methods listed with badges
    - Description of approach
  Right (ML):
    - 4 methods listed with badges
    - Description of benefits
         │
         ▼
User understands how forecast is made
```

### Workflow 5: Error Scenario
```
API Returns Error
         │
         ▼
Loading state disappears
         │
         ▼
Error message displayed:
"Unable to load forecasting data. 
 Ensure Flask API is running."
         │
         ▼
User sees helpful guidance
         │
         ▼
User can check Flask API status
```

## Responsive Design Views

### Desktop (1200px+)
```
┌─────────────────────────────────────────────────┐
│ Header                                          │
│ Navigation Tabs                                 │
│ ┌──────────────────────────────────────────────┐
│ │ Metric Selector (buttons in row)             │
│ │ ┌────────────────────────────────────────┐  │
│ │ │ Chart (full width, 400px height)     │  │
│ │ └────────────────────────────────────────┘  │
│ │ ┌────────────────────────────────────────┐  │
│ │ │ Table (full width)                   │  │
│ │ └────────────────────────────────────────┘  │
│ │ ┌──────────────────┐ ┌──────────────────┐  │
│ │ │ Methodology (2   │ │ Insights (3      │  │
│ │ │ cards in row)    │ │ cards in row)    │  │
│ │ └──────────────────┘ └──────────────────┘  │
│ │ ┌────────────────────────────────────────┐  │
│ │ │ Quality Metrics (4 cards in row)      │  │
│ │ └────────────────────────────────────────┘  │
│ └──────────────────────────────────────────────┘
│ Footer                                         │
└─────────────────────────────────────────────────┘
```

### Tablet (768px-1200px)
```
┌───────────────────────────────┐
│ Header                        │
│ Navigation Tabs               │
│ ┌───────────────────────────┐│
│ │ Metric (2 buttons stacked)││
│ │ ┌─────────────────────┐  ││
│ │ │ Chart               │  ││
│ │ └─────────────────────┘  ││
│ │ ┌─────────────────────┐  ││
│ │ │ Table               │  ││
│ │ └─────────────────────┘  ││
│ │ ┌──────────┐ ┌──────────┐││
│ │ │Methodology           ││
│ │ │(cards in column)     ││
│ │ └──────────┴──────────┘││
│ │ ┌──────────┐ ┌──────────┐││
│ │ │Insights (2            ││
│ │ │cards per row)         ││
│ │ └──────────┴──────────┘││
│ │ ┌──────────┴──────────┐││
│ │ │ Quality (2 per row) ││
│ │ └─────────────────────┘││
│ └───────────────────────────┘│
│ Footer                        │
└───────────────────────────────┘
```

### Mobile (<768px)
```
┌──────────────┐
│ Header       │
│ Nav Tabs     │
│ (scrollable) │
├──────────────┤
│ Metric Sel.  │
│ (1 per row)  │
├──────────────┤
│ Chart        │
│ (responsive) │
├──────────────┤
│ Table        │
│ (scrollable) │
├──────────────┤
│ Methodology  │
│ (1 per row)  │
├──────────────┤
│ Insights     │
│ (1 per row)  │
├──────────────┤
│ Quality      │
│ (1 per row)  │
├──────────────┤
│ Footer       │
└──────────────┘
```

## Color Legend

```
Chart Colors:
  ━━━ Purple (#667eea)  = Forecast values
  ───  Green (#82ca9d)  = Actual reference
  ░░░░ Light Blue       = Confidence band

Table Colors:
  Blue text             = Statistical forecast
  Purple text           = ML correction
  Green background      = Final forecast
  Orange/Red borders    = Confidence bounds

Cards:
  Purple border         = Statistical methodology
  Dark purple border    = ML methodology
  Green border          = Strengths
  Red border            = Limitations
  Orange border         = Recommendations
```

## Accessibility Features Visible

```
✓ High contrast text (WCAG AA)
✓ Clear button labels
✓ Descriptive section headers
✓ Hover states on interactive elements
✓ Color + text differentiation (not color only)
✓ Keyboard navigable
✓ Screen reader friendly
✓ Semantic HTML structure
```

## Performance Indicators

```
Load States:
  Loading... ← While fetching data
  
Complete State:
  All sections visible and interactive
  
Error State:
  Error message with suggestion
  Retry option available
  
Success State:
  Data displayed with no errors
  Charts rendering smoothly
  Tables fully visible
```

---

**Visual Guide Version:** 1.0
**Last Updated:** January 18, 2026
**Status:** ✅ Production Ready
