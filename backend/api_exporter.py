"""
AGIS JSON API Output Layer
Exports governance intelligence insights as structured JSON for dashboard consumption

This layer serves as the bridge between analytics engine and React frontend
"""

import json
from datetime import datetime
from agis_engine import AGISAnalyticsEngine


class AGISAPIExporter:
    """Export AGIS analytics as governance-ready JSON APIs"""
    
    def __init__(self, engine):
        self.engine = engine
    
    def export_silent_failure_insights(self):
        """API: Region-wise silent failure risk assessment"""
        return {
            "api": "silent_failures",
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_regions": len(self.engine.regions),
                "critical_count": len(self.engine.silent_failures[
                    self.engine.silent_failures['severity'] == 'CRITICAL'
                ]),
                "high_count": len(self.engine.silent_failures[
                    self.engine.silent_failures['severity'] == 'HIGH'
                ]),
                "avg_silent_failure_score": round(
                    self.engine.silent_failures['silent_failure_score'].mean(), 3
                )
            },
            "regions": self.engine.silent_failures.to_dict('records')
        }
    
    def export_service_resilience(self):
        """API: Service resilience trends and recovery analysis"""
        return {
            "api": "service_resilience",
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "overall_sri_score": round(self.engine.sri_scores['sri_score'].mean(), 3),
                "excellent_count": len(self.engine.sri_scores[
                    self.engine.sri_scores['resilience'] == 'EXCELLENT'
                ]),
                "good_count": len(self.engine.sri_scores[
                    self.engine.sri_scores['resilience'] == 'GOOD'
                ]),
                "fair_count": len(self.engine.sri_scores[
                    self.engine.sri_scores['resilience'] == 'FAIR'
                ]),
                "poor_count": len(self.engine.sri_scores[
                    self.engine.sri_scores['resilience'] == 'POOR'
                ])
            },
            "regions": self.engine.sri_scores.to_dict('records')
        }
    
    def export_bottleneck_analysis(self):
        """API: Capacity and processing bottleneck heatmap"""
        return {
            "api": "bottlenecks",
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "critical_bottleneck_regions": self.engine.bottlenecks[
                    self.engine.bottlenecks['severity'] == 'CRITICAL'
                ]['region'].tolist(),
                "avg_bottleneck_score": round(
                    self.engine.bottlenecks['bottleneck_score'].mean(), 3
                ),
                "total_van_visits": int(self.engine.bottlenecks['mobile_van_visits'].sum()),
                "avg_capacity_utilization": round(
                    self.engine.bottlenecks['capacity_utilization'].mean(), 1
                )
            },
            "regions": self.engine.bottlenecks.to_dict('records')
        }
    
    def export_governance_insights(self):
        """API: Policy-ready governance intelligence signals"""
        return {
            "api": "governance_insights",
            "timestamp": datetime.now().isoformat(),
            "insights": self.engine.governance_insights
        }
    
    def export_anomaly_alerts(self):
        """API: Classified anomaly events for governance response"""
        anomalies_dict = self.engine.anomalies.to_dict('records') if len(self.engine.anomalies) > 0 else []
        
        return {
            "api": "anomalies",
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_anomalies": len(anomalies_dict),
                "system_shocks": len([a for a in anomalies_dict if a['anomaly_type'] == 'SYSTEM_SHOCK']),
                "policy_shocks": len([a for a in anomalies_dict if a['anomaly_type'] == 'POLICY_SHOCK']),
                "social_shocks": len([a for a in anomalies_dict if a['anomaly_type'] == 'SOCIAL_SHOCK']),
                "trust_shocks": len([a for a in anomalies_dict if a['anomaly_type'] == 'TRUST_SHOCK'])
            },
            "events": anomalies_dict
        }
    
    def export_dashboard_summary(self):
        """API: Complete governance dashboard snapshot"""
        return {
            "api": "dashboard_summary",
            "timestamp": datetime.now().isoformat(),
            "governance_status": {
                "overall_health": "AT_RISK" if (
                    self.engine.silent_failures['silent_failure_score'].mean() > 0.4
                ) else "STABLE",
                "critical_alerts": len(self.engine.silent_failures[
                    self.engine.silent_failures['severity'] == 'CRITICAL'
                ]),
                "high_priority_interventions": len(self.engine.bottlenecks[
                    self.engine.bottlenecks['severity'] == 'CRITICAL'
                ])
            },
            "key_metrics": {
                "silent_failure_avg": round(
                    self.engine.silent_failures['silent_failure_score'].mean(), 3
                ),
                "service_resilience_avg": round(
                    self.engine.sri_scores['sri_score'].mean(), 3
                ),
                "bottleneck_avg": round(
                    self.engine.bottlenecks['bottleneck_score'].mean(), 3
                )
            },
            "top_risk_regions": self.engine.silent_failures.nlargest(5, 'silent_failure_score')[
                ['region', 'silent_failure_score', 'severity', 'explanation']
            ].to_dict('records'),
            "bottom_resilience_regions": self.engine.sri_scores.nlargest(5, 'sri_score')[
                ['region', 'sri_score', 'resilience', 'stress_duration_months']
            ].to_dict('records'),
            "top_bottleneck_regions": self.engine.bottlenecks.nlargest(5, 'bottleneck_score')[
                ['region', 'bottleneck_score', 'severity', 'recommendation']
            ].to_dict('records')
        }
    
    def export_all_apis(self):
        """Export all APIs as single JSON structure"""
        return {
            "system": "Aadhaar Governance Intelligence System",
            "version": "1.0",
            "exported_at": datetime.now().isoformat(),
            "apis": {
                "silent_failures": self.export_silent_failure_insights(),
                "service_resilience": self.export_service_resilience(),
                "bottlenecks": self.export_bottleneck_analysis(),
                "anomalies": self.export_anomaly_alerts(),
                "governance_insights": self.export_governance_insights(),
                "dashboard_summary": self.export_dashboard_summary()
            }
        }


def export_all(engine_results):
    """Export all APIs to JSON files"""
    
    exporter = AGISAPIExporter(engine_results)
    
    # Export individual APIs
    apis = {
        'silent_failures.json': exporter.export_silent_failure_insights(),
        'service_resilience.json': exporter.export_service_resilience(),
        'bottlenecks.json': exporter.export_bottleneck_analysis(),
        'anomalies.json': exporter.export_anomaly_alerts(),
        'governance_insights.json': exporter.export_governance_insights(),
        'dashboard_summary.json': exporter.export_dashboard_summary(),
        'all_apis.json': exporter.export_all_apis()
    }
    
    # Write files
    for filename, data in apis.items():
        with open(f'../frontend/public/data/{filename}', 'w') as f:
            json.dump(data, f, indent=2, default=str)
        print(f"✓ Exported {filename}")
    
    return apis


if __name__ == "__main__":
    from agis_engine import main as run_engine
    engine, results = run_engine()
    
    exporter = AGISAPIExporter(engine)
    
    print("\n" + "="*70)
    print("EXPORTING JSON APIS FOR FRONTEND")
    print("="*70)
    
    # Sample exports
    print("\n[SILENT FAILURES API]")
    sf_api = exporter.export_silent_failure_insights()
    print(json.dumps(sf_api, indent=2, default=str)[:500] + "...")
    
    print("\n[SERVICE RESILIENCE API]")
    sri_api = exporter.export_service_resilience()
    print(json.dumps(sri_api, indent=2, default=str)[:500] + "...")
    
    print("\n[GOVERNANCE INSIGHTS API]")
    gi_api = exporter.export_governance_insights()
    print(json.dumps(gi_api, indent=2, default=str)[:500] + "...")
    
    print("\n✓ All APIs ready for React dashboard consumption")
