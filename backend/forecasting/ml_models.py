"""
AGIS Policy-Grade Forecasting: Machine Learning Models
======================================================

This module implements LIMITED ML models for RESIDUAL CORRECTION only.
ML is SECONDARY (30%) and used to correct statistical forecast errors.

Method: XGBoost Regressor
- Best for: Capturing non-linear patterns in forecast residuals
- Input: Lag features, rolling stats, seasonal indicators
- Role: Learn "what did statistical model miss?"

Why NOT use deep learning?
- Aadhaar data is monthly (short timeseries, max 36 months)
- RNNs/LSTMs need 100+ samples to avoid overfitting
- Tree-based models work better with small data + categorical features
- Tree models are auditable (feature importance)

Philosophy:
- ML should improve, not replace, statistical forecasts
- All ML predictions are explainable
- Weights are adjustable (not black-box)

Author: AGIS Data Science Team
Date: Jan 2026
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_absolute_percentage_error
import warnings
warnings.filterwarnings('ignore')


class MLResidualCorrector:
    """
    Learn patterns in statistical forecast RESIDUALS using ML.
    
    Why this approach?
    - Statistical forecasts capture 80% of signal
    - ML learns the remaining 20% (non-linear + interaction effects)
    - Much easier to train on residuals than raw data
    - Prevents overfitting on small monthly data
    """
    
    def __init__(self, name="residual_corrector"):
        """
        Initialize ML residual corrector.
        
        Args:
            name: Model description
        """
        self.name = name
        self.model = None
        self.scaler = StandardScaler()
        self.feature_names = None
        self.feature_importance = None
        self.is_trained = False
    
    def create_features(self, timeseries, statistical_forecast):
        """
        CREATE FEATURES for ML model
        
        Philosophy: Use domain knowledge to create meaningful features
        - NOT raw embeddings or black-box feature engineering
        - Each feature is EXPLAINABLE to auditors
        
        Features:
        1. Lag Features (history)
           - Enrollment(t-1), (t-3), (t-6)
           - What was enrollment last month? 3 months ago? 6 months ago?
        
        2. Rolling Statistics (volatility)
           - Rolling mean (recent trend)
           - Rolling std (recent volatility)
           - Enrollment instability indicator
        
        3. Seasonal Indicators (calendar)
           - Month of year (Jan=1, Dec=12)
           - Quarter (Q1, Q2, Q3, Q4)
           - Post-holiday season, fiscal year effects
        
        4. Forecast Error (residual)
           - (Actual - Statistical Forecast)
           - What did statistical model miss?
        
        Args:
            timeseries: pd.Series or array of actual values
            statistical_forecast: pd.Series or array of statistical forecast
        
        Returns:
            X: DataFrame of features
            y: Target (residuals to learn)
        """
        # Convert to arrays if needed
        actual_vals = timeseries.values if hasattr(timeseries, 'values') else np.array(timeseries)
        forecast_vals = statistical_forecast.values if hasattr(statistical_forecast, 'values') else np.array(statistical_forecast)
        
        # Ensure forecast is the right length (first 36 months for training)
        if len(forecast_vals) != len(actual_vals):
            forecast_vals = forecast_vals[:len(actual_vals)]
        
        df = pd.DataFrame({
            'actual': actual_vals,
            'forecast': forecast_vals,
            'residual': actual_vals - forecast_vals
        })
        
        # Lag features
        df['lag_1'] = df['actual'].shift(1)
        df['lag_3'] = df['actual'].shift(3)
        df['lag_6'] = df['actual'].shift(6)
        
        # Rolling statistics
        df['rolling_mean_3'] = df['actual'].rolling(window=3, min_periods=1).mean()
        df['rolling_std_3'] = df['actual'].rolling(window=3, min_periods=1).std().fillna(0)
        df['rolling_mean_6'] = df['actual'].rolling(window=6, min_periods=1).mean()
        df['rolling_std_6'] = df['actual'].rolling(window=6, min_periods=1).std().fillna(0)
        
        # Seasonal indicators
        df['month'] = pd.to_datetime(timeseries.index).month if hasattr(timeseries.index, 'day') else [i % 12 + 1 for i in range(len(timeseries))]
        df['quarter'] = ((pd.to_datetime(timeseries.index).month - 1) // 3 + 1) if hasattr(timeseries.index, 'day') else [((i % 12) // 3 + 1) for i in range(len(timeseries))]
        
        # Forecast error
        df['forecast_error'] = df['residual']
        
        # Drop NaN rows (from lag features)
        df = df.dropna()
        
        # Prepare X and y
        feature_cols = ['lag_1', 'lag_3', 'lag_6', 'rolling_mean_3', 'rolling_std_3', 
                       'rolling_mean_6', 'rolling_std_6', 'month', 'quarter']
        X = df[feature_cols].copy()
        y = df['residual'].copy()
        
        self.feature_names = feature_cols
        
        return X, y
    
    def train_xgboost(self, X_train, y_train, X_val=None, y_val=None):
        """
        Train XGBoost model on residuals.
        
        Why XGBoost?
        - Small data friendly (only need 20-30 samples)
        - Handles categorical features (month, quarter)
        - Tree-based (explainable via feature importance)
        - Fast, no hyperparameter tuning needed
        - Industry standard for structured data forecasting
        
        Args:
            X_train: Training features
            y_train: Training residuals
            X_val: Validation features (optional)
            y_val: Validation residuals (optional)
        
        Returns:
            metrics: Training/validation performance
        """
        try:
            from xgboost import XGBRegressor
        except ImportError:
            print("❌ XGBoost not installed. Falling back to RandomForest.")
            return self.train_random_forest(X_train, y_train, X_val, y_val)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train model
        self.model = XGBRegressor(
            n_estimators=50,          # Small ensemble (avoid overfitting)
            max_depth=3,              # Shallow trees (interpretable)
            learning_rate=0.1,        # Conservative learning
            random_state=42,
            verbosity=0
        )
        
        self.model.fit(X_train_scaled, y_train, verbose=False)
        self.is_trained = True
        
        # Extract feature importance
        self.feature_importance = dict(zip(self.feature_names, self.model.feature_importances_))
        
        # Evaluate
        y_pred_train = self.model.predict(X_train_scaled)
        train_mae = mean_absolute_error(y_train, y_pred_train)
        train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
        
        metrics = {
            'model_type': 'XGBoost',
            'train_mae': train_mae,
            'train_rmse': train_rmse,
            'n_features': len(self.feature_names),
            'feature_importance': self.feature_importance
        }
        
        # Validation metrics
        if X_val is not None and y_val is not None:
            X_val_scaled = self.scaler.transform(X_val)
            y_pred_val = self.model.predict(X_val_scaled)
            val_mae = mean_absolute_error(y_val, y_pred_val)
            val_rmse = np.sqrt(mean_squared_error(y_val, y_pred_val))
            metrics['val_mae'] = val_mae
            metrics['val_rmse'] = val_rmse
        
        return metrics
    
    def train_random_forest(self, X_train, y_train, X_val=None, y_val=None):
        """
        Fallback: Train Random Forest for residual correction.
        
        Args:
            X_train, y_train, X_val, y_val: Training and validation data
        
        Returns:
            metrics: Training/validation performance
        """
        from sklearn.ensemble import RandomForestRegressor
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        
        # Train model
        self.model = RandomForestRegressor(
            n_estimators=20,
            max_depth=3,
            random_state=42,
            n_jobs=-1
        )
        
        self.model.fit(X_train_scaled, y_train)
        self.is_trained = True
        
        # Feature importance
        self.feature_importance = dict(zip(self.feature_names, self.model.feature_importances_))
        
        # Evaluate
        y_pred_train = self.model.predict(X_train_scaled)
        train_mae = mean_absolute_error(y_train, y_pred_train)
        train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
        
        metrics = {
            'model_type': 'RandomForest',
            'train_mae': train_mae,
            'train_rmse': train_rmse,
            'n_features': len(self.feature_names),
            'feature_importance': self.feature_importance
        }
        
        if X_val is not None and y_val is not None:
            X_val_scaled = self.scaler.transform(X_val)
            y_pred_val = self.model.predict(X_val_scaled)
            val_mae = mean_absolute_error(y_val, y_pred_val)
            val_rmse = np.sqrt(mean_squared_error(y_val, y_pred_val))
            metrics['val_mae'] = val_mae
            metrics['val_rmse'] = val_rmse
        
        return metrics
    
    def predict_residual_correction(self, X_new):
        """
        Predict residual correction for new data.
        
        These predictions are ADDED to statistical forecast to correct it.
        
        Args:
            X_new: New features
        
        Returns:
            correction: Residual correction amounts
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train_xgboost() first.")
        
        X_new_scaled = self.scaler.transform(X_new)
        correction = self.model.predict(X_new_scaled)
        
        return correction
    
    def explain_feature_importance(self):
        """
        Explain which features matter most for ML correction.
        
        Plain English explanation for auditors.
        """
        if self.feature_importance is None:
            return "Model not trained yet."
        
        sorted_features = sorted(self.feature_importance.items(), key=lambda x: x[1], reverse=True)
        
        explanation = """
        FEATURE IMPORTANCE: What does ML learn?
        ======================================
        
        ML learns from these features (ranked by importance):
        """
        
        for i, (feature, importance) in enumerate(sorted_features[:5], 1):
            explanation += f"\n{i}. {feature}: {importance*100:.1f}%"
            
            # Add interpretation
            if feature == 'forecast_error':
                explanation += "\n   → ML remembers when statistical model made big errors"
            elif feature.startswith('lag_'):
                lag = feature.split('_')[1]
                explanation += f"\n   → ML uses enrollment {lag} months ago as reference"
            elif feature.startswith('rolling_'):
                explanation += "\n   → ML detects volatility patterns"
            elif feature == 'month':
                explanation += "\n   → ML captures month-of-year seasonality"
            elif feature == 'quarter':
                explanation += "\n   → ML captures quarterly patterns"
        
        explanation += """
        
        What this means:
        - Features with high importance are reliable for correction
        - Features with low importance may not be needed
        - If "month" is high: Strong seasonal patterns
        - If "rolling_std" is high: Volatility matters
        """
        
        return explanation
