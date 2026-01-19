"""
AGIS Forecasting Package
========================

Subpackage containing advanced forecasting components:
- statistical_models.py: 70% statistical forecasting (Moving Avg, Exp Smoothing, Holt-Winters, STL)
- ml_models.py: 30% ML residual correction (XGBoost on residuals)
- hybrid_forecast.py: Combines statistical (70%) + ML (30%)
- agis_forecasting_orchestrator.py: Main orchestrator

Usage:
    from forecasting.agis_forecasting_orchestrator import AGISForecastingOrchestrator
    
    orchestrator = AGISForecastingOrchestrator()
    orchestrator.train_from_data(enrolment_ts, demographic_ts)
    forecast = orchestrator.forecast_enrolment(horizon=6)

Author: AGIS Data Science Team
Date: Jan 2026
"""
