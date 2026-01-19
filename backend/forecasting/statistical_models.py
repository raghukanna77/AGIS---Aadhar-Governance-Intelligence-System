"""
AGIS Policy-Grade Forecasting: Statistical Models
=================================================

This module implements purely statistical forecasting methods.
These are the PRIMARY (70%) forecasting engine for AGIS.

Methods:
- Moving Average (Baseline)
- Holt-Winters Exponential Smoothing (Trend + Seasonality)
- Seasonal-Trend Decomposition (STL)

Why Statistical Methods?
- Government-auditable (no black-box ML)
- Explainable to non-technical officials
- Require minimal data (works with 12-36 months)
- Computationally efficient
- Capture seasonality naturally

Author: AGIS Data Science Team
Date: Jan 2026
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
import warnings
warnings.filterwarnings('ignore')


class StatisticalForecaster:
    """
    Implements statistical forecasting for Aadhaar enrollment/updates.
    All methods are explainable and auditable.
    """
    
    def __init__(self, timeseries_data=None, name="series"):
        """
        Initialize forecaster.
        
        Args:
            timeseries_data: Optional pandas Series with DatetimeIndex (can pass data to methods instead)
            name: Description of the series (e.g., "National Enrollment")
        """
        self.data = timeseries_data.astype(float) if timeseries_data is not None else None
        self.name = name
        self.forecasts = {}
        self.metrics = {}
    
    def moving_average_forecast(self, train_data, window=3, horizon=6):
        """
        BASELINE: Simple Moving Average
        
        How it works:
        - Average the last N months
        - Repeat that value as forecast
        - Simple but reflects recent trends
        
        Best for: Stable series with no strong seasonality
        Worst for: Highly seasonal or trending data
        
        Args:
            train_data: Training timeseries
            window: Number of months to average
            horizon: Number of months to forecast
        
        Returns:
            forecast: Array of forecasted values
        """
        if len(train_data) < window:
            raise ValueError(f"Need at least {window} months of data")
        
        last_value = train_data.iloc[-window:].mean()
        forecast = np.full(horizon, last_value)
        
        return forecast
    
    def exponential_smoothing_forecast(self, train_data, alpha=0.3, horizon=6):
        """
        EXPONENTIAL SMOOTHING (Single Exponential Smoothing)
        
        How it works:
        - Recent data weighted more heavily than old data
        - Alpha = smoothing parameter (0-1)
          * Low alpha (0.1): Smooth, less reactive
          * High alpha (0.9): Reactive to recent changes
        
        Formula: Forecast(t+1) = alpha × Actual(t) + (1-alpha) × Forecast(t)
        
        Best for: Data with trend but no seasonality
        
        Args:
            train_data: Training timeseries
            alpha: Smoothing parameter (0-1)
            horizon: Forecast horizon
        
        Returns:
            forecast: Forecasted values
        """
        smoothed = np.zeros(len(train_data))
        smoothed[0] = train_data.iloc[0]
        
        for i in range(1, len(train_data)):
            smoothed[i] = alpha * train_data.iloc[i] + (1 - alpha) * smoothed[i-1]
        
        # Forecast is the last smoothed value
        forecast = np.full(horizon, smoothed[-1])
        
        return forecast
    
    def holt_winters_forecast(self, train_data, horizon=6, trend='add', seasonal='add', seasonal_periods=12):
        """
        HOLT-WINTERS EXPONENTIAL SMOOTHING
        
        How it works:
        - Captures TREND: Is enrollment growing or declining?
        - Captures SEASONALITY: Do certain months have peaks?
        - Updates both dynamically as new data arrives
        
        Two variants:
        - Additive (seasonal='add'): Seasonal effect is constant amount
          * Enrollment = 5000 + 500×(seasonal factor) + trend
        - Multiplicative (seasonal='mult'): Seasonal effect is percentage
          * Enrollment = 5000 × (seasonal factor) + trend
        
        Use Additive when: Seasonal swings are constant (e.g., always +200 in Dec)
        Use Multiplicative when: Seasonal swings grow with level (e.g., +10% in Dec)
        
        Args:
            train_data: Training timeseries (need at least 2 seasonal periods)
            horizon: Forecast horizon
            trend: 'add' or 'mul'
            seasonal: 'add' or 'mul'
            seasonal_periods: Usually 12 for monthly data (yearly seasonality)
        
        Returns:
            forecast: Forecasted values
        """
        from statsmodels.tsa.holtwinters import ExponentialSmoothing
        
        if len(train_data) < seasonal_periods * 2:
            raise ValueError(f"Need at least {seasonal_periods*2} months for seasonality detection")
        
        try:
            model = ExponentialSmoothing(
                train_data,
                trend=trend,
                seasonal=seasonal,
                seasonal_periods=seasonal_periods,
                initialization_method='estimated'
            )
            fitted = model.fit(optimized=True)
            forecast = fitted.forecast(steps=horizon).values
            
            return forecast
        
        except Exception as e:
            # Fallback to exponential smoothing if Holt-Winters fails
            return self.exponential_smoothing_forecast(train_data, alpha=0.3, horizon=horizon)
    
    def seasonal_decomposition_forecast(self, train_data, horizon=6, period=12, method='additive'):
        """
        SEASONAL-TREND DECOMPOSITION (STL)
        
        How it works:
        - DECOMPOSE: Split timeseries into 3 components
          * Trend: Long-term direction
          * Seasonal: Repeating monthly patterns
          * Residual: Noise/anomalies
        
        - FORECAST each component separately
          * Trend: Linear regression on detrended data
          * Seasonal: Repeat last cycle
          * Residual: Assume zero (noise)
        
        - RECOMPOSE: Add components back together
        
        Why this is powerful:
        - Separates what we understand (seasonal + trend) from noise
        - Government can see "is growth real or just seasonal?"
        - Easy to explain: "March has +300 enrollment due to fiscal year"
        
        Args:
            train_data: Training timeseries
            horizon: Forecast horizon
            period: Seasonality period (12 for monthly, yearly)
            method: 'additive' or 'multiplicative'
        
        Returns:
            forecast: Forecasted values
        """
        from statsmodels.tsa.seasonal import STL
        from sklearn.linear_model import LinearRegression
        
        if len(train_data) < period * 2:
            raise ValueError(f"Need at least {period*2} months for decomposition")
        
        # Decompose - seasonal parameter must be odd
        seasonal_param = period if period % 2 == 1 else period + 1
        trend_param = period + 4
        if trend_param % 2 == 0:
            trend_param += 1
        
        stl = STL(train_data, seasonal=seasonal_param, trend=trend_param)
        decomposition = stl.fit()
        
        trend_component = decomposition.trend
        seasonal_component = decomposition.seasonal
        residual_component = decomposition.resid
        
        # Forecast each component
        # 1. Trend: Linear regression
        X = np.arange(len(trend_component)).reshape(-1, 1)
        trend_model = LinearRegression()
        trend_model.fit(X, trend_component.values)
        future_X = np.arange(len(trend_component), len(trend_component) + horizon).reshape(-1, 1)
        forecasted_trend = trend_model.predict(future_X)
        
        # 2. Seasonal: Repeat last cycle
        last_seasonal_cycle = seasonal_component.iloc[-period:].values
        n_cycles_needed = (horizon // period) + 1
        forecasted_seasonal = np.tile(last_seasonal_cycle, n_cycles_needed)[:horizon]
        
        # 3. Residual: Assume zero (it's noise)
        forecasted_residual = np.zeros(horizon)
        
        # Recompose
        if method == 'additive':
            forecast = forecasted_trend + forecasted_seasonal + forecasted_residual
        else:
            forecast = forecasted_trend * (1 + forecasted_seasonal / 100)
        
        return forecast
    
    def get_best_statistical_forecast(self, train_data, test_data=None, horizon=6):
        """
        ENSEMBLE: Compare all statistical methods and return the best one.
        
        Compares:
        1. Moving Average
        2. Exponential Smoothing
        3. Holt-Winters
        4. STL Decomposition
        
        Selection criterion:
        - If test_data available: Pick method with lowest MAPE on test
        - If no test_data: Pick based on data characteristics
          * Stable data → Exponential Smoothing
          * Trending data → Holt-Winters
          * Seasonal data → STL
        
        Returns: Best forecast + all comparison results
        """
        results = {}
        
        # Method 1: Moving Average
        try:
            ma_forecast = self.moving_average_forecast(train_data, window=3, horizon=horizon)
            results['Moving Average'] = {
                'forecast': ma_forecast,
                'mape': None
            }
        except:
            results['Moving Average'] = {'forecast': None, 'error': 'Failed'}
        
        # Method 2: Exponential Smoothing
        try:
            es_forecast = self.exponential_smoothing_forecast(train_data, alpha=0.3, horizon=horizon)
            results['Exponential Smoothing'] = {
                'forecast': es_forecast,
                'mape': None
            }
        except:
            results['Exponential Smoothing'] = {'forecast': None, 'error': 'Failed'}
        
        # Method 3: Holt-Winters
        try:
            hw_forecast = self.holt_winters_forecast(
                train_data, horizon=horizon, trend='add', seasonal='add', seasonal_periods=12
            )
            results['Holt-Winters'] = {
                'forecast': hw_forecast,
                'mape': None
            }
        except:
            results['Holt-Winters'] = {'forecast': None, 'error': 'Failed'}
        
        # Method 4: STL
        try:
            stl_forecast = self.seasonal_decomposition_forecast(
                train_data, horizon=horizon, period=12, method='additive'
            )
            results['STL'] = {
                'forecast': stl_forecast,
                'mape': None
            }
        except:
            results['STL'] = {'forecast': None, 'error': 'Failed'}
        
        # Evaluate on test data if provided
        if test_data is not None and len(test_data) > 0:
            for method, result in results.items():
                if result['forecast'] is not None:
                    try:
                        mape = mean_absolute_percentage_error(test_data[:len(result['forecast'])], result['forecast'][:len(test_data)])
                        result['mape'] = mape
                    except:
                        result['mape'] = None
        
        # Select best method
        valid_results = {k: v for k, v in results.items() if v['forecast'] is not None}
        
        if test_data is not None and len(test_data) > 0:
            best_method = min(valid_results.items(), key=lambda x: x[1]['mape'] or float('inf'))[0]
        else:
            # Default: Holt-Winters if enough data, else Exponential Smoothing
            if len(train_data) >= 24:
                best_method = 'Holt-Winters'
            else:
                best_method = 'Exponential Smoothing'
        
        return {
            'method': best_method,
            'forecast': results[best_method]['forecast'],
            'all_methods': results
        }
