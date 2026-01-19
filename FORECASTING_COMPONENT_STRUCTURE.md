# Forecasting Section - Component Structure & Usage Guide

## Navigation Structure

```
AGIS Dashboard
├── 📊 Overview          (Key metrics & risk regions)
├── 🔴 Silent Failures   (Silent failure analysis)
├── 💪 Resilience        (Service resilience trends)
├── 🚨 Bottlenecks       (Capacity bottleneck analysis)
├── 📋 Policy Insights   (Governance insights)
└── 📈 FORECASTING       (NEW - 6-month forecast)
    ├── Metric Selector
    ├── Forecast Chart
    ├── Detailed Table
    ├── Model Methodology
    ├── Forecast Insights
    ├── Quality Metrics
    └── Footer
```

## ForecastingAnalysis Component Anatomy

```
ForecastingAnalysis.js (React Component)
│
├── State Management
│   ├── forecastData - Forecast API response
│   ├── selectedMetric - Active metric (enrolment/demographic/silent_failures/capacity)
│   ├── loading - Loading state
│   ├── error - Error state
│   └── confidence - Confidence level (95%)
│
├── API Integration
│   └── fetchForecastData() - Calls /api/forecast/summary
│
├── Data Preparation
│   ├── chartData - Transforms API response for Recharts
│   ├── metricForecast - Selected metric forecast
│   └── periods - 6-month period labels
│
└── Render Sections
    ├── Header (Title & Description)
    ├── Metric Selector (4 buttons)
    ├── Forecast Chart (ComposedChart)
    ├── Forecast Table (Period values)
    ├── Methodology Cards (Stat + ML)
    ├── Insights Cards (Strengths/Limitations/Recommendations)
    ├── Quality Metrics (4 cards)
    └── Footer Note
```

## Component Props Flow

```
App.js
│
└─ activeTab === 'forecasting'
   └─ <ForecastingAnalysis />
      │
      ├─ State: selectedMetric (enrolment)
      │
      ├─ API Call: /api/forecast/summary
      │  └─ Response: {
      │     forecasts: {
      │       enrolment: { forecast: [], lower_bound: [], upper_bound: [] },
      │       demographic: {...},
      │       silent_failures: {...},
      │       capacity: {...}
      │     },
      │     validation_metrics: { mae, mape, ... },
      │     current_values: { enrolment, demographic, ... }
      │  }
      │
      ├─ Render: Metric Buttons
      │  └─ onClick: setSelectedMetric()
      │
      ├─ Render: Forecast Chart
      │  └─ Data: chartData (transformed)
      │
      ├─ Render: Forecast Table
      │  └─ Data: metricForecast periods
      │
      └─ Render: Methodology & Insights
         └─ Static content
```

## Metric Selection Data Flow

```
┌─────────────────────────────────────────┐
│  User clicks metric button (e.g., "Demographic")  │
└────────────────┬────────────────────────┘
                 │
                 ▼
        setSelectedMetric('demographic')
                 │
                 ▼
     useEffect triggers (dependency: selectedMetric)
                 │
                 ▼
         fetchForecastData()
                 │
                 ▼
    axios.get(/api/forecast/summary)
                 │
                 ▼
      setForecastData(response.data)
                 │
                 ▼
     metricForecast = forecastData.forecasts['demographic']
                 │
                 ▼
      chartData = transform(metricForecast)
                 │
                 ▼
   Component re-renders with new data
```

## Chart Component Structure

```
ComposedChart (Recharts)
│
├─ CartesianGrid (Background grid)
├─ XAxis (Periods: Month+1, Month+2, ...)
├─ YAxis (Values)
├─ Tooltip (Hover details)
├─ Legend (Component labels)
│
├─ Defs (Color gradients)
│   └─ linearGradient "colorUpper"
│
├─ Area (Confidence band upper)
│   └─ dataKey="upper"
│       fill="url(#colorUpper)"
│       name="Upper Bound (95%)"
│
├─ Area (Confidence band lower)
│   └─ dataKey="lower"
│       fill="white"
│       name="Lower Bound (95%)"
│
├─ Line (Forecast - solid)
│   └─ dataKey="forecast"
│       stroke="#8884d8" (Purple)
│       strokeWidth={3}
│
└─ Line (Actual reference - dashed)
    └─ dataKey="actual"
        stroke="#82ca9d" (Green)
        strokeDasharray="5 5"
```

## CSS Module Organization

```
ForecastingAnalysis.css
│
├─ Base Styles
│  ├─ .forecasting-analysis (Container)
│  ├─ .forecast-loading (Loading state)
│  └─ .forecast-error (Error state)
│
├─ Header Section
│  ├─ .forecast-header
│  ├─ .forecast-header h3
│  └─ .forecast-subtitle
│
├─ Metric Selector
│  ├─ .metric-selector
│  ├─ .metric-buttons (Grid)
│  └─ .metric-btn (Button with hover/active states)
│
├─ Chart Section
│  ├─ .forecast-chart-section
│  ├─ .confidence-selector
│  └─ .no-data
│
├─ Table Section
│  ├─ .forecast-table-section
│  ├─ .table-container
│  ├─ .forecast-table
│  │  ├─ thead, th (Header styling)
│  │  ├─ tbody, tr, td (Row styling)
│  │  └─ .forecast-row (Hover effects)
│  │     ├─ .period (Period column)
│  │     ├─ .forecast-val (Statistical)
│  │     ├─ .ml-val (ML correction)
│  │     ├─ .final-val (Final forecast)
│  │     ├─ .lower-val (Lower bound)
│  │     └─ .upper-val (Upper bound)
│  │
│  ├─ Methodology Section
│  │  ├─ .methodology-section
│  │  ├─ .methodology-grid
│  │  └─ .methodology-card
│  │     ├─ .method-list
│  │     ├─ .method-badge
│  │     └─ .ml (ML variant)
│  │
│  ├─ Insights Section
│  │  ├─ .forecast-insights
│  │  ├─ .insights-grid
│  │  └─ .insight-card
│  │     ├─ .strengths
│  │     ├─ .limitations
│  │     └─ .recommendations
│  │
│  ├─ Data Quality Section
│  │  ├─ .data-quality
│  │  ├─ .quality-metrics (Grid)
│  │  └─ .quality-card
│  │     ├─ .quality-label
│  │     ├─ .quality-value
│  │     └─ .quality-detail
│  │
│  └─ Footer
│     ├─ .forecast-footer
│     └─ .note
│
└─ Responsive Design
   ├─ @media (max-width: 768px)
   ├─ @media (max-width: 480px)
   └─ Grid/flex adjustments
```

## Data Transformation Example

```javascript
// Raw API Response
{
  forecasts: {
    enrolment: {
      forecast: [7910, 7796, 8022, 7678, 8115, 8202],
      lower_bound: [7100, 6900, 6800, 6600, 6400, 6200],
      upper_bound: [8700, 8700, 9200, 8700, 9800, 10200]
    }
  }
}

// Transformed to chartData
[
  {
    period: "Month+1",
    actual: 10050,              // Reference (simulated)
    forecast: 7910,             // Statistical + ML
    lower: 7100,                // 95% lower bound
    upper: 8700                 // 95% upper bound
  },
  {
    period: "Month+2",
    actual: 10120,
    forecast: 7796,
    lower: 6900,
    upper: 8700
  },
  // ... 4 more months
]

// Table display
Period      | Statistical | ML Corr | Final    | Lower | Upper
─────────────────────────────────────────────────────────────
Month+1     | 7910        | -791    | 7910     | 7100  | 8700
Month+2     | 7796        | -779    | 7796     | 6900  | 8700
...
```

## Error Handling Flow

```
Try to fetch data
    │
    ├─ Success ─→ setForecastData(response.data)
    │             Render chart and tables
    │
    └─ Error ──→ setError(message)
                 Render error message
                 Display helpful suggestion
```

## State Management Summary

| State | Type | Purpose | Default |
|-------|------|---------|---------|
| `forecastData` | Object | API response data | null |
| `selectedMetric` | String | Active metric tab | 'enrolment' |
| `loading` | Boolean | Data fetching status | true |
| `error` | String | Error message | null |
| `confidence` | String | Confidence level | '95%' |

## Event Handlers

```javascript
// Metric Selection
onClick={handleMetricClick}
  └─ setSelectedMetric(metric)
     └─ Triggers useEffect → fetchForecastData()

// API Fetch
useEffect(() => {
  fetchForecastData()
}, [selectedMetric])  // Re-fetch when metric changes

// Chart Interactions
tooltip onMouseMove → Show detailed values
legend onClick → Toggle line visibility (if enabled)
```

## Performance Considerations

1. **Memoization**: Consider useMemo for chartData transformation
2. **API Caching**: Could implement caching to avoid repeated calls
3. **Lazy Loading**: Forecasts load on tab selection
4. **Component Size**: Smaller child components for better performance
5. **Chart Optimization**: Recharts handles large datasets efficiently

## Accessibility Features

- Semantic HTML structure
- Color contrasts meet WCAG AA
- Keyboard navigation support
- Screen reader friendly labels
- Descriptive button titles
- ARIA labels on interactive elements

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+
- Mobile browsers (iOS Safari, Chrome Mobile)

---

**Component Version:** 1.0
**Last Updated:** January 18, 2026
**Status:** ✅ Production Ready
