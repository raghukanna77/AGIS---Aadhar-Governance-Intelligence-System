"""
AGIS Forecasting Orchestrator
=============================

Main module that coordinates all forecasting components:
- Statistical models (70%)
- ML residual correction (30%)
- Hybrid combination
- Validation & reporting

This is the PRIMARY ENTRY POINT for forecasting. Use this to:
1. Train forecasting models on historical data
2. Generate forecasts for Aadhaar metrics
3. Validate against actual values
4. Generate stakeholder reports

Architecture:
    AGISForecastingOrchestrator
    ├── StatisticalForecaster (70%)
    │   ├── Moving Average
    │   ├── Exponential Smoothing
    │   ├── Holt-Winters
    │   └── STL Decomposition
    ├── MLResidualCorrector (30%)
    │   └── XGBoost on residuals
    └── HybridForecast
        └── Combines (0.7×Stat + 0.3×ML)

Usage:
    orchestrator = AGISForecastingOrchestrator()
    orchestrator.train_from_data(enrolment_data, demographic_data)
    forecast = orchestrator.forecast_enrolment(horizon=6)
    report = orchestrator.generate_report('enrolment')

Author: AGIS Data Science Team
Date: Jan 2026
"""

import pandas as pd
import numpy as np
from datetime import datetime
import traceback

# Import forecasting components
try:
    from forecasting.statistical_models import StatisticalForecaster
    from forecasting.ml_models import MLResidualCorrector
    from forecasting.hybrid_forecast import HybridForecast
except ImportError:
    # Fallback for different import paths
    from .statistical_models import StatisticalForecaster
    from .ml_models import MLResidualCorrector
    from .hybrid_forecast import HybridForecast


class AGISForecastingOrchestrator:
    """
    Orchestrate all forecasting operations for AGIS.
    
    This module is stateful - you train it once, then use it for
    multiple forecasts without retraining.
    """
    
    def __init__(self):
        """Initialize forecasting orchestrator."""
        self.stat_forecaster = StatisticalForecaster()
        self.ml_correctors = {}  # One per metric
        self.hybrid_forecasters = {}  # One per metric
        self.training_data = {}
        self.is_trained = False
    
    def train_from_data(self, enrolment_ts, demographic_ts=None, 
                        silent_failures_ts=None, capacity_ts=None,
                        engagement_ts=None, stress_ts=None):
        """
        Train forecasting models on historical timeseries data.
        
        Process:
        1. Validate data quality
        2. Train statistical models (fast, no parameters)
        3. Train ML models on residuals (learns what stats miss)
        4. Create hybrid forecasters (70/30 combo)
        
        Args:
            enrolment_ts: pd.Series of monthly enrollments
            demographic_ts: pd.Series of demographic updates
            silent_failures_ts: pd.Series of silent failures
            capacity_ts: pd.Series of capacity stress
            engagement_ts: pd.Series of engagement levels
            stress_ts: pd.Series of system stress
        
        Returns:
            status: Training summary
        """
        
        print("=" * 70)
        print("AGIS FORECASTING SYSTEM - TRAINING")
        print("=" * 70)
        
        # Prepare metric names and data
        metrics = {}
        if enrolment_ts is not None:
            metrics['enrolment'] = enrolment_ts
        if demographic_ts is not None:
            metrics['demographic'] = demographic_ts
        if silent_failures_ts is not None:
            metrics['silent_failures'] = silent_failures_ts
        if capacity_ts is not None:
            metrics['capacity'] = capacity_ts
        if engagement_ts is not None:
            metrics['engagement'] = engagement_ts
        if stress_ts is not None:
            metrics['stress'] = stress_ts
        
        if not metrics:
            raise ValueError("At least one timeseries required for training")
        
        # Train forecasters
        for metric_name, ts in metrics.items():
            print(f"\n📊 Training forecast for: {metric_name}")
            
            # Validate data
            if len(ts) < 12:
                print(f"   ⚠️  Only {len(ts)} samples (need ≥12 months)")
                continue
            
            # Remove NaN/Inf
            ts_clean = ts.dropna()
            ts_clean = ts_clean[np.isfinite(ts_clean)]
            
            print(f"   ✓ Data: {len(ts_clean)} samples")
            print(f"   ✓ Range: {ts_clean.min():.0f} to {ts_clean.max():.0f}")
            print(f"   ✓ Mean: {ts_clean.mean():.0f} ± {ts_clean.std():.0f}")
            
            # Statistical forecast (always works)
            print(f"   → Statistical models... ", end='')
            stat_forecaster = StatisticalForecaster()
            print("✓")
            
            # ML model (requires sufficient data)
            ml_corrector = MLResidualCorrector(name=f"ml_{metric_name}")
            
            if len(ts_clean) >= 20:
                print(f"   → ML residual correction... ", end='')
                try:
                    # Create features
                    stat_forecast = stat_forecaster.holt_winters_forecast(ts_clean)
                    X, y = ml_corrector.create_features(ts_clean, stat_forecast)
                    
                    # Train ML model
                    metrics_ml = ml_corrector.train_xgboost(X, y)
                    
                    print(f"✓ ({metrics_ml['model_type']})")
                    print(f"     MAE: {metrics_ml['train_mae']:.1f}")
                    
                except Exception as e:
                    print(f"⚠️  Skipped")
                    print(f"     Reason: {str(e)[:60]}")
            else:
                print(f"   → ML residual correction... ⚠️  Insufficient data ({len(ts_clean)} < 20)")
            
            # Create hybrid forecaster
            hybrid = HybridForecast(stat_forecaster, ml_corrector)
            
            # Store
            self.stat_forecasters = stat_forecaster
            self.ml_correctors[metric_name] = ml_corrector
            self.hybrid_forecasters[metric_name] = hybrid
            self.training_data[metric_name] = ts_clean
        
        self.is_trained = True
        
        print("\n" + "=" * 70)
        print(f"✓ TRAINING COMPLETE")
        print(f"  Metrics trained: {len(self.hybrid_forecasters)}")
        print(f"  ML models: {sum(1 for m in self.ml_correctors.values() if m.is_trained)}/{len(self.ml_correctors)}")
        print("=" * 70)
        
        return {
            'status': 'success',
            'metrics_trained': list(self.hybrid_forecasters.keys()),
            'ml_models_trained': [k for k, v in self.ml_correctors.items() if v.is_trained]
        }
    
    def forecast_metric(self, metric_name, horizon=6, method='holt_winters'):
        """
        Generate forecast for a specific metric.
        
        Args:
            metric_name: 'enrolment', 'demographic', 'silent_failures', etc.
            horizon: Forecast horizon in months (default 6)
            method: Forecasting method
        
        Returns:
            forecast_dict: Complete forecast with bands and confidence
        """
        
        if metric_name not in self.hybrid_forecasters:
            raise ValueError(f"Metric '{metric_name}' not trained. Train first.")
        
        ts = self.training_data[metric_name]
        hybrid = self.hybrid_forecasters[metric_name]
        
        # Generate forecast
        forecast = hybrid.forecast(ts, horizon=horizon, method=method)
        
        return forecast
    
    def forecast_all(self, horizon=6):
        """
        Generate forecasts for all trained metrics.
        
        Args:
            horizon: Forecast horizon in months
        
        Returns:
            forecasts: Dict of {metric: forecast_dict}
        """
        
        forecasts = {}
        for metric_name in self.hybrid_forecasters.keys():
            forecasts[metric_name] = self.forecast_metric(metric_name, horizon)
        
        return forecasts
    
    # Convenience methods for specific metrics
    def forecast_enrolment(self, horizon=6):
        """Forecast Aadhaar enrollments."""
        return self.forecast_metric('enrolment', horizon) if 'enrolment' in self.hybrid_forecasters else None
    
    def forecast_demographic(self, horizon=6):
        """Forecast demographic updates."""
        return self.forecast_metric('demographic', horizon) if 'demographic' in self.hybrid_forecasters else None
    
    def forecast_silent_failures(self, horizon=6):
        """Forecast silent failures."""
        return self.forecast_metric('silent_failures', horizon) if 'silent_failures' in self.hybrid_forecasters else None
    
    def forecast_capacity(self, horizon=6):
        """Forecast capacity stress."""
        return self.forecast_metric('capacity', horizon) if 'capacity' in self.hybrid_forecasters else None
    
    def forecast_engagement(self, horizon=6):
        """Forecast engagement levels."""
        return self.forecast_metric('engagement', horizon) if 'engagement' in self.hybrid_forecasters else None
    
    def forecast_stress(self, horizon=6):
        """Forecast system stress."""
        return self.forecast_metric('stress', horizon) if 'stress' in self.hybrid_forecasters else None
    
    def validate_forecast(self, metric_name, actual_values):
        """
        Validate forecast against actual values.
        
        Args:
            metric_name: Metric to validate
            actual_values: Actual observed values
        
        Returns:
            metrics: MAE, RMSE, MAPE, etc.
        """
        
        if metric_name not in self.hybrid_forecasters:
            raise ValueError(f"Metric '{metric_name}' not forecasted.")
        
        # Generate forecast
        forecast = self.forecast_metric(metric_name)
        
        # Validate
        hybrid = self.hybrid_forecasters[metric_name]
        metrics = hybrid.validate_forecast(actual_values, forecast)
        
        return metrics
    
    def generate_report(self, metric_name):
        """
        Generate plain-English report for government stakeholders.
        
        Args:
            metric_name: Metric name
        
        Returns:
            report: Text report
        """
        
        if metric_name not in self.hybrid_forecasters:
            raise ValueError(f"Metric '{metric_name}' not trained.")
        
        ts = self.training_data[metric_name]
        forecast = self.forecast_metric(metric_name)
        hybrid = self.hybrid_forecasters[metric_name]
        
        report = hybrid.generate_report(ts, forecast)
        
        return report
    
    def get_feature_importance(self, metric_name):
        """
        Get explanation of what ML learned for this metric.
        
        Args:
            metric_name: Metric to explain
        
        Returns:
            explanation: Plain-English explanation
        """
        
        if metric_name not in self.ml_correctors:
            return f"No ML model for {metric_name}"
        
        ml = self.ml_correctors[metric_name]
        
        if not ml.is_trained:
            return f"ML model for {metric_name} not trained (insufficient data)"
        
        return ml.explain_feature_importance()
    
    def get_status(self):
        """Get status of forecasting system."""
        
        status = {
            'trained': self.is_trained,
            'metrics': list(self.hybrid_forecasters.keys()),
            'ml_enabled': {k: v.is_trained for k, v in self.ml_correctors.items()},
            'timestamp': datetime.now().isoformat()
        }
        
        return status
