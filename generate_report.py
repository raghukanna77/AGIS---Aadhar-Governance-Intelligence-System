import sys
import os
sys.path.insert(0, 'd:\\uidai\\backend')
os.chdir('d:\\uidai\\backend')

from agis_engine import AGISAnalyticsEngine
import json

# Initialize engine
engine = AGISAnalyticsEngine(
    '../data/raw/enrolment_data.csv',
    '../data/raw/demographic_updates.csv',
    '../data/raw/biometric_updates.csv'
)

# Build all analytics
engine.build_interaction_baselines()
engine.detect_silent_failures()
engine.compute_service_resilience_intelligence()
engine.analyze_bottlenecks()
engine.classify_anomalies()
engine.generate_governance_insights()

print("="*100)
print("SILENT FAILURES ANALYSIS")
print("="*100)
print(engine.silent_failures.to_string())

print("\n" + "="*100)
print("SERVICE RESILIENCE INTELLIGENCE (SRI)")
print("="*100)
print(engine.sri_scores.to_string())

print("\n" + "="*100)
print("BOTTLENECK ANALYSIS")
print("="*100)
print(engine.bottlenecks.to_string())

print("\n" + "="*100)
print("ANOMALIES CLASSIFICATION")
print("="*100)
if len(engine.anomalies) > 0:
    print(engine.anomalies.to_string())
else:
    print("No anomalies detected")

print("\n" + "="*100)
print("GOVERNANCE INSIGHTS")
print("="*100)
print(json.dumps(engine.governance_insights, indent=2))
