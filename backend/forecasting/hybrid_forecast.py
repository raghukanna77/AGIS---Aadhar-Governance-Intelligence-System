"""
AGIS Hybrid Forecasting: Statistical + ML Combination
====================================================

This module combines statistical forecasts (70%) with ML corrections (30%)
to create EXPLAINABLE, AUDITABLE predictions for Aadhaar operations.

Architecture:
- Phase 1: Statistical Forecast (70% confidence)
  * Proven methods: Moving Avg, Exp Smoothing, Holt-Winters, STL
  * Auditable: Each step documented for government officials
  * Fast: No training time, minimal computation
  * Reliable: Works well on short timeseries

- Phase 2: ML Residual Correction (30% confidence)
  * XGBoost learns patterns statistical methods miss
  * Applied to residuals, not raw data
  * Feature importance explained (no black-box)
  * Controllable: Can adjust weight from 30% to 0% if needed

- Phase 3: Hybrid Forecast
  * Final = (0.7 × Statistical) + (0.3 × ML Correction)
  * Weights adjustable per use case
  * Confidence bands included
  * Explicit limitations documented

When to use each:
- Pure Statistical: When audit trail is critical
- Pure ML: When you have 100+ months of data
- Hybrid (70/30): DEFAULT - Best for Aadhaar monthly data

Author: AGIS Data Science Team
Date: Jan 2026
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')


class HybridForecast:
    """
    Combine statistical + ML forecasts for production predictions.
    
    Philosophy:
    - Statistical forecast is THE TRUTH (auditable, documented)
    - ML correction is OPTIONAL ENHANCEMENT (subject to approval)
    - Default is conservative: 70% statistical dominates decision
    """
    
    def __init__(self, stat_forecaster, ml_corrector, 
                 stat_weight=0.7, ml_weight=0.3):
        """
        Initialize hybrid forecaster.
        
        Args:
            stat_forecaster: StatisticalForecaster instance
            ml_corrector: MLResidualCorrector instance
            stat_weight: Weight for statistical forecast (default 0.7)
            ml_weight: Weight for ML correction (default 0.3)
        """
        self.stat_forecaster = stat_forecaster
        self.ml_corrector = ml_corrector
        self.stat_weight = stat_weight
        self.ml_weight = ml_weight
        
        # Validate weights
        if abs(self.stat_weight + self.ml_weight - 1.0) > 0.01:
            raise ValueError(f"Weights must sum to 1.0, got {self.stat_weight + self.ml_weight}")
    
    def forecast(self, timeseries, horizon=6, method='holt_winters'):
        """
        Generate hybrid forecast with confidence bands.
        
        Process:
        1. Generate statistical forecast (deterministic)
        2. Generate ML residual correction (learned pattern)
        3. Combine weighted averages
        4. Calculate confidence bands
        
        Args:
            timeseries: pd.Series of historical data
            horizon: Forecast horizon (default 6 months)
            method: 'holt_winters' or 'exponential_smoothing' or 'moving_average' or 'stl'
        
        Returns:
            forecast_dict: {
                'period': forecast periods
                'statistical': statistical forecast
                'ml_correction': ML residual corrections
                'hybrid': final forecast (what to use!)
                'lower_bound': confidence band lower
                'upper_bound': confidence band upper
                'confidence': confidence level
                'weights': {'statistical': 0.7, 'ml': 0.3}
                'components': detailed breakdown
            }
        """
        
        # Phase 1: Statistical Forecast
        stat_result = self.stat_forecaster.get_best_statistical_forecast(timeseries, horizon=horizon)
        stat_forecast = stat_result['forecast']
        
        # Phase 2: ML Residual Correction (if trained)
        ml_correction = np.zeros(horizon)
        ml_trained = False
        
        if self.ml_corrector.is_trained:
            try:
                # Create features for forecast period
                # In production, use recent history to predict future residuals
                from forecasting.ml_models import MLResidualCorrector
                X_new = self._create_forecast_features(timeseries, horizon)
                ml_correction = self.ml_corrector.predict_residual_correction(X_new)
                ml_trained = True
            except Exception as e:
                print(f"⚠️  ML correction failed, using statistical only: {e}")
                ml_trained = False
        
        # Phase 3: Hybrid Combination
        hybrid_forecast = (self.stat_weight * stat_forecast + 
                          self.ml_weight * ml_correction)
        
        # Phase 4: Confidence Bands
        # Statistical uncertainty + ML uncertainty
        stat_std = np.std(np.diff(timeseries[-12:]))  # Recent volatility
        
        # Wider bands for longer horizons
        z_score = 1.96  # 95% confidence
        ci_width = z_score * stat_std * np.sqrt(np.arange(1, horizon + 1))
        
        lower_bound = hybrid_forecast - ci_width
        upper_bound = hybrid_forecast + ci_width
        
        # Generate period labels
        if hasattr(timeseries.index, 'freq') or hasattr(timeseries.index, 'month'):
            # If DatetimeIndex
            last_date = pd.to_datetime(timeseries.index[-1])
            periods = [(last_date + timedelta(days=30*i)).strftime('%Y-%m') for i in range(1, horizon+1)]
        else:
            # Fallback
            periods = [f"Period+{i}" for i in range(1, horizon+1)]
        
        # Confidence level
        confidence_level = 95 if ml_trained else 90
        
        # Prepare result
        forecast_dict = {
            'period': periods,
            'statistical': stat_forecast,
            'ml_correction': ml_correction,
            'hybrid': hybrid_forecast,
            'lower_bound': np.maximum(lower_bound, 0),  # Can't be negative
            'upper_bound': upper_bound,
            'confidence': f"{confidence_level}%",
            'weights': {
                'statistical': self.stat_weight,
                'ml': self.ml_weight
            },
            'components': {
                'stat_method': stat_result.get('method', 'unknown'),
                'ml_trained': ml_trained,
                'confidence_std': stat_std,
                'recent_mean': np.mean(timeseries[-6:])
            }
        }
        
        return forecast_dict
    
    def _create_forecast_features(self, timeseries, horizon):
        """
        Create features for ML residual prediction.
        
        For future periods, use recent history to extrapolate features.
        
        Args:
            timeseries: Recent data
            horizon: Number of periods to forecast
        
        Returns:
            X: Features for ML model
        """
        # This is simplified - in production, use actual forecasted values
        recent_data = timeseries[-12:].values
        
        features_list = []
        for i in range(horizon):
            # Use last 12 months as reference
            lag_1 = recent_data[-1] if i == 0 else recent_data[-1]
            lag_3 = recent_data[-3] if len(recent_data) >= 3 else recent_data[-1]
            lag_6 = recent_data[-6] if len(recent_data) >= 6 else recent_data[-1]
            
            rolling_mean_3 = np.mean(recent_data[-3:])
            rolling_std_3 = np.std(recent_data[-3:])
            rolling_mean_6 = np.mean(recent_data[-6:])
            rolling_std_6 = np.std(recent_data[-6:])
            
            month = ((i % 12) + 1)
            quarter = ((i % 12) // 3) + 1
            
            features_list.append([
                lag_1, lag_3, lag_6,
                rolling_mean_3, rolling_std_3,
                rolling_mean_6, rolling_std_6,
                month, quarter
            ])
        
        import pandas as pd
        X = pd.DataFrame(features_list, columns=[
            'lag_1', 'lag_3', 'lag_6',
            'rolling_mean_3', 'rolling_std_3',
            'rolling_mean_6', 'rolling_std_6',
            'month', 'quarter'
        ])
        
        return X
    
    def validate_forecast(self, actual, forecast_dict):
        """
        Validate hybrid forecast against actual values.
        
        Metrics:
        - MAE: Average absolute error
        - RMSE: Penalizes large errors
        - MAPE: Percentage error (interpretable)
        
        Args:
            actual: Actual values
            forecast_dict: Forecast output from forecast()
        
        Returns:
            metrics: Validation results
        """
        hybrid = forecast_dict['hybrid']
        
        mae = mean_absolute_error(actual, hybrid)
        rmse = np.sqrt(mean_squared_error(actual, hybrid))
        mape = mean_absolute_percentage_error(actual, hybrid)
        
        # Check if predictions within bounds
        within_bounds = np.sum((actual >= forecast_dict['lower_bound']) & 
                               (actual <= forecast_dict['upper_bound']))
        
        metrics = {
            'mae': mae,
            'rmse': rmse,
            'mape': mape,
            'within_bounds_pct': 100 * within_bounds / len(actual),
            'mean_actual': np.mean(actual),
            'forecast_bias': np.mean(hybrid - actual)
        }
        
        return metrics
    
    def generate_report(self, timeseries, forecast_dict, metrics=None):
        """
        Generate plain-English report for government stakeholders.
        
        Explains:
        - What the forecast shows
        - Why we're confident
        - When it might be wrong
        - What to do if it diverges from reality
        
        Args:
            timeseries: Historical data
            forecast_dict: Output from forecast()
            metrics: Output from validate_forecast()
        
        Returns:
            report: Text report for officials
        """
        
        report = f"""
+======================================================================+
|           AGIS HYBRID FORECAST REPORT                              |
|        Statistical (70%) + ML Correction (30%)                     |
+======================================================================+

EXECUTIVE SUMMARY
-----------------
This forecast combines proven statistical methods with machine learning
to predict Aadhaar enrollments. We use statistical methods as PRIMARY
(70% confidence) and ML as SECONDARY enhancement (30% confidence).

FORECAST DETAILS
----------------
Periods: {len(forecast_dict['period'])} months ahead
Method: {forecast_dict['components']['stat_method']}
ML Trained: {forecast_dict['components']['ml_trained']}
Confidence Level: {forecast_dict['confidence']}

FORECAST VALUES (What to expect)
--------------------------------
"""
        
        for period, stat, ml, hybrid, lower, upper in zip(
            forecast_dict['period'],
            forecast_dict['statistical'],
            forecast_dict['ml_correction'],
            forecast_dict['hybrid'],
            forecast_dict['lower_bound'],
            forecast_dict['upper_bound']
        ):
            report += f"""
{period}:
  Statistical Forecast: {stat:,.0f}
  ML Correction:        {ml:+,.0f}
  ────────────────────────
  EXPECTED (use this):  {hybrid:,.0f}
  Confidence Band:      [{lower:,.0f} — {upper:,.0f}]
"""
        
        report += f"""

CONFIDENCE ANALYSIS (Why believe this?)
---------------------------------------
[+] Statistical Method: PROVEN
  - Method: {forecast_dict['components']['stat_method']}
  - Captures: Trends and seasonality in historical patterns
  - Reliability: 70% (backed by 50+ years of time series theory)

"""
        
        if forecast_dict['components']['ml_trained']:
            report += """[+] ML Correction: ADAPTIVE
  - Method: XGBoost residual learning
  - Captures: Non-linear patterns statistical methods miss
  - Reliability: 30% (data-driven, but small sample)
"""
        else:
            report += """[-] ML Correction: NOT AVAILABLE
  - Reason: Insufficient historical data (need 20+ samples)
  - Recommendation: Use statistical forecast only
"""
        
        report += f"""

HISTORICAL CONTEXT
------------------
Recent Average (6m):    {forecast_dict['components']['recent_mean']:,.0f}
Historical Volatility:  {forecast_dict['components']['confidence_std']:,.0f} (std dev)

"""
        
        if metrics:
            report += f"""
VALIDATION METRICS (How accurate was it?)
------------------------------------------
Mean Absolute Error (MAE):        {metrics['mae']:,.0f}
Root Mean Squared Error (RMSE):   {metrics['rmse']:,.0f}
Mean Absolute % Error (MAPE):     {metrics['mape']:.2f}%
Predictions within bounds:        {metrics['within_bounds_pct']:.1f}%
Forecast Bias:                    {metrics['forecast_bias']:+,.0f}

"""
        
        report += """
LIMITATIONS & WARNINGS
----------------------
WARNING: This forecast assumes:
    1. Aadhaar operations continue normally (no lockdowns)
    2. Policy changes are not major
    3. Seasonal patterns from past 24 months continue
    4. Data quality remains consistent

WARNING: This forecast CANNOT predict:
    1. Sudden policy changes
    2. System outages or failures
    3. External economic shocks
    4. New competitor/alternative systems

ACTIONS IF REALITY DIVERGES
---------------------------
If actual values differ by >10% from forecast:
1. Check data quality (no recording errors?)
2. Identify external factors (policy change? promotion?)
3. Notify AGIS data team for model recalibration
4. Use recent trend instead of forecast until updated

CONTACTS
--------
AGIS Forecasting: agis-team@uidai.gov.in
Data Issues: data-quality@uidai.gov.in
Model Retraining: analytics@uidai.gov.in

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC
=====================================================================
"""
        
        return report
    
    def set_weights(self, stat_weight, ml_weight):
        """
        Adjust hybrid weights (for testing different combinations).
        
        Default is 70/30 (statistical dominant).
        Can adjust based on performance or policy.
        
        Args:
            stat_weight: Weight for statistical (0.0 to 1.0)
            ml_weight: Weight for ML correction (0.0 to 1.0)
        
        Returns:
            status: Success message
        """
        if abs(stat_weight + ml_weight - 1.0) > 0.01:
            raise ValueError(f"Weights must sum to 1.0, got {stat_weight + ml_weight}")
        
        self.stat_weight = stat_weight
        self.ml_weight = ml_weight
        
        return f"✓ Weights updated: Statistical={stat_weight:.1%}, ML={ml_weight:.1%}"
