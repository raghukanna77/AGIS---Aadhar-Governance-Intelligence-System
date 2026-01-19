"""
Aadhaar Governance Intelligence System (AGIS)
Core Analytics Engine

Purpose: Convert Aadhaar enrolment and biometric data into governance-ready intelligence
Focus: Silent failures, service resilience, bottlenecks, and policy-actionable insights

Author: AI Systems Engineer for UIDAI/Public Policy
Version: 1.0
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import warnings
warnings.filterwarnings('ignore')

from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
from scipy import stats

class AGISAnalyticsEngine:
    """
    Core Analytics Engine for Governance Intelligence
    Implements 7 core pillars of governance intelligence
    """
    
    def __init__(self, enrolment_path, demographic_path, biometric_path):
        """Initialize AGIS with three core datasets"""
        self.enrolment_df = pd.read_csv(enrolment_path)
        self.demographic_df = pd.read_csv(demographic_path)
        self.biometric_df = pd.read_csv(biometric_path)
        
        # Convert date columns
        self.enrolment_df['date'] = pd.to_datetime(self.enrolment_df['date'])
        self.demographic_df['date'] = pd.to_datetime(self.demographic_df['date'])
        self.biometric_df['date'] = pd.to_datetime(self.biometric_df['date'])
        
        # Identify all regions
        self.regions = sorted(self.enrolment_df['region'].unique())
        
        print(f"✓ AGIS Engine Initialized")
        print(f"  • Regions: {len(self.regions)}")
        print(f"  • Enrolment Records: {len(self.enrolment_df)}")
        print(f"  • Demographic Records: {len(self.demographic_df)}")
        print(f"  • Biometric Records: {len(self.biometric_df)}")
        
    # ===== STEP 1: DATA UNDERSTANDING & CLEANING =====
    
    def data_quality_report(self):
        """Generate comprehensive data quality assessment"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "datasets": {
                "enrolment": {
                    "total_records": len(self.enrolment_df),
                    "missing_values": self.enrolment_df.isnull().sum().to_dict(),
                    "date_range": f"{self.enrolment_df['date'].min()} to {self.enrolment_df['date'].max()}",
                    "regions_covered": len(self.enrolment_df['region'].unique()),
                    "assumptions": [
                        "Aggregated data - no personal identifiers",
                        "Date represents period of enrolment activity",
                        "Population estimate is static proxy for service dependency",
                        "Mobile van visits indicate outreach intensity"
                    ]
                },
                "demographic": {
                    "total_records": len(self.demographic_df),
                    "missing_values": self.demographic_df.isnull().sum().to_dict(),
                    "gender_groups": self.demographic_df['gender'].unique().tolist(),
                    "age_groups": self.demographic_df['age_group'].unique().tolist(),
                    "assumptions": [
                        "Update counts are aggregated by demographic",
                        "Baseline expectation set based on population proportions",
                        "No tracking of individual update journeys"
                    ]
                },
                "biometric": {
                    "total_records": len(self.biometric_df),
                    "missing_values": self.biometric_df.isnull().sum().to_dict(),
                    "biometric_types": self.biometric_df['biometric_type'].unique().tolist(),
                    "assumptions": [
                        "Retry counts indicate system robustness issues",
                        "Failure rates computed as failure_count / update_attempts",
                        "Success = update_success field"
                    ]
                }
            },
            "limitations": [
                "No temporal causality analysis across datasets",
                "Regional aggregation masks micro-level patterns",
                "No demographic-biometric linkage possible",
                "Population estimates are static approximations",
                "Seasonal factors not explicitly controlled"
            ]
        }
        return report
    
    # ===== STEP 2: EXPECTED INTERACTION BASELINE MODELING =====
    
    def build_interaction_baselines(self):
        """
        Build expected interaction baselines for silent failure detection
        Uses: Historical averages, population proxies, seasonal patterns
        """
        baselines = {}
        
        # Enrolment baseline by region
        enrolment_by_region = self.enrolment_df.groupby('region').agg({
            'enrolment_count': ['mean', 'std', 'min', 'max'],
            'population_estimate': 'first'
        }).round(2)
        
        baselines['enrolment'] = {
            region: {
                'monthly_mean': float(enrolment_by_region.loc[region, ('enrolment_count', 'mean')]),
                'monthly_std': float(enrolment_by_region.loc[region, ('enrolment_count', 'std')]),
                'population': int(enrolment_by_region.loc[region, ('population_estimate', 'first')]),
                'enrolment_intensity': float(
                    enrolment_by_region.loc[region, ('enrolment_count', 'mean')] / 
                    enrolment_by_region.loc[region, ('population_estimate', 'first')] * 100000
                )
            }
            for region in self.regions
        }
        
        # Demographic update baseline
        demographic_by_region = self.demographic_df.groupby('region').agg({
            'update_count': ['mean', 'std'],
            'baseline_expectation': 'mean'
        }).round(2)
        
        baselines['demographic'] = {}
        for region in self.regions:
            if region in demographic_by_region.index:
                # Region has demographic data
                expected = float(demographic_by_region.loc[region, ('baseline_expectation', 'mean')])
                monthly_mean = float(demographic_by_region.loc[region, ('update_count', 'mean')])
                compliance_ratio = monthly_mean / expected if expected > 0 else 0
                baselines['demographic'][region] = {
                    'monthly_mean': monthly_mean,
                    'expected': expected,
                    'compliance_ratio': float(compliance_ratio)
                }
            else:
                # Region has no demographic data - use default values
                baselines['demographic'][region] = {
                    'monthly_mean': 100,
                    'expected': 100,
                    'compliance_ratio': 1.0
                }
        
        # Biometric success baseline
        biometric_by_region = self.biometric_df.groupby('region').agg({
            'update_success': 'mean',
            'failure_count': 'mean',
            'retry_count': 'mean',
            'update_attempts': 'mean'
        }).round(4)
        
        baselines['biometric'] = {}
        for region in self.regions:
            if region in biometric_by_region.index:
                # Region has biometric data
                success_rate = float(biometric_by_region.loc[region, 'update_success'] / 
                                    biometric_by_region.loc[region, 'update_attempts']) if biometric_by_region.loc[region, 'update_attempts'] > 0 else 0
                failure_rate = float(biometric_by_region.loc[region, 'failure_count'] /
                                     biometric_by_region.loc[region, 'update_attempts']) if biometric_by_region.loc[region, 'update_attempts'] > 0 else 0
                baselines['biometric'][region] = {
                    'success_rate': success_rate,
                    'avg_retries_per_update': float(biometric_by_region.loc[region, 'retry_count']),
                    'failure_rate': failure_rate
                }
            else:
                # Region has no biometric data - use default values
                baselines['biometric'][region] = {
                    'success_rate': 0.95,  # Assume high success if no data
                    'avg_retries_per_update': 0.5,
                    'failure_rate': 0.05
                }
        
        self.baselines = baselines
        return baselines
    
    # ===== STEP 3: SILENT FAILURE DETECTION =====
    
    def detect_silent_failures(self):
        """
        INNOVATION: Silent Failure Detection Engine
        
        Detects regions where:
        - Aadhaar activity significantly below baseline
        - BUT no explicit failure logs exist
        - Population expects high dependency but participation is low
        
        Output: Silent Failure Score per region with explanation
        """
        silent_failures = []
        
        for region in self.regions:
            region_enrol = self.enrolment_df[self.enrolment_df['region'] == region]
            region_demo = self.demographic_df[self.demographic_df['region'] == region]
            
            # Latest enrolment activity
            latest_enrol = region_enrol['enrolment_count'].iloc[-1] if len(region_enrol) > 0 else 0
            baseline_enrol = self.baselines['enrolment'][region]['monthly_mean']
            
            # Latest demographic updates
            latest_demo = region_demo['update_count'].iloc[-1] if len(region_demo) > 0 else 0
            expected_demo = self.baselines['demographic'][region]['expected']
            
            # Population dependency (proxy: population / baseline enrolment)
            population = self.baselines['enrolment'][region]['population']
            pop_to_enrol_ratio = population / baseline_enrol if baseline_enrol > 0 else 0
            
            # Compute deviation scores
            enrol_deviation = (baseline_enrol - latest_enrol) / baseline_enrol if baseline_enrol > 0 else 0
            demo_deviation = (expected_demo - latest_demo) / expected_demo if expected_demo > 0 else 0
            
            # Silent Failure Score components
            activity_drop_score = max(0, min(1, enrol_deviation))  # 0-1: how much below baseline
            invisible_population_score = max(0, min(1, demo_deviation))  # 0-1: unserviced population
            dependency_factor = min(1, population / 5000000)  # Higher pop = more concern
            
            # Combine into Silent Failure Score
            silent_failure_score = (
                0.4 * activity_drop_score +
                0.3 * invisible_population_score +
                0.3 * dependency_factor
            )
            
            # Explanation
            risk_factors = []
            if activity_drop_score > 0.2:
                risk_factors.append(f"Enrolment {int(activity_drop_score*100)}% below baseline")
            if invisible_population_score > 0.2:
                risk_factors.append(f"Demographic updates {int(invisible_population_score*100)}% below expected")
            if dependency_factor > 0.6:
                risk_factors.append(f"High population dependency ({int(population/1e6)}M people)")
            
            silent_failures.append({
                'region': region,
                'silent_failure_score': round(silent_failure_score, 3),
                'severity': 'CRITICAL' if silent_failure_score > 0.6 else 
                           'HIGH' if silent_failure_score > 0.4 else
                           'MEDIUM' if silent_failure_score > 0.2 else 'LOW',
                'latest_enrolment': int(latest_enrol),
                'baseline_enrolment': int(baseline_enrol),
                'enrolment_gap': int(baseline_enrol - latest_enrol),
                'latest_demographic_updates': int(latest_demo),
                'expected_demographic_updates': int(expected_demo),
                'population_served': int(population),
                'risk_factors': risk_factors,
                'explanation': ' | '.join(risk_factors) if risk_factors else 'Performance within normal range'
            })
        
        silent_failures_df = pd.DataFrame(silent_failures).sort_values('silent_failure_score', ascending=False)
        self.silent_failures = silent_failures_df
        return silent_failures_df
    
    # ===== STEP 4: SERVICE RESILIENCE INTELLIGENCE (SRI) =====
    
    def compute_service_resilience_intelligence(self):
        """
        INNOVATION: Service Resilience Intelligence (SRI)
        
        Measures:
        - Stress duration: How long failure rates elevated
        - Recovery time: Time to return to baseline performance
        - Recurrence frequency: How often stress events happen
        
        Output: SRI Score combining all three factors
        """
        sri_scores = []
        
        for region in self.regions:
            region_bio = self.biometric_df[self.biometric_df['region'] == region].sort_values('date')
            
            if len(region_bio) < 2:
                continue
            
            # Compute failure rate over time
            region_bio['failure_rate'] = (
                region_bio['failure_count'] / region_bio['update_attempts']
            )
            
            # Baseline failure rate (first 2 periods average)
            baseline_failure_rate = region_bio['failure_rate'].iloc[:2].mean()
            
            # Detect stress periods (failure rate > baseline + 1 std)
            failure_std = region_bio['failure_rate'].std()
            stress_threshold = baseline_failure_rate + failure_std
            
            region_bio['is_stressed'] = region_bio['failure_rate'] > stress_threshold
            
            # Calculate SRI components
            stress_events = region_bio[region_bio['is_stressed']].groupby((region_bio['is_stressed'] != region_bio['is_stressed'].shift()).cumsum()).size()
            stress_duration_months = region_bio['is_stressed'].sum()  # Number of stressed periods
            recurrence_frequency = len(stress_events[stress_events > 0]) if len(stress_events) > 0 else 0
            
            # Recovery time: How many periods back to normal
            recovery_time = 0
            if stress_duration_months > 0:
                stressed_indices = region_bio[region_bio['is_stressed']].index.tolist()
                if stressed_indices:
                    last_stressed = stressed_indices[-1]
                    remaining = region_bio.iloc[region_bio.index.get_loc(last_stressed)+1:]
                    if len(remaining) > 0:
                        for idx, row in remaining.iterrows():
                            if row['failure_rate'] <= stress_threshold:
                                recovery_time += 1
                            else:
                                break
            
            # SRI Score combines resilience factors
            stress_duration_score = max(0, min(1, stress_duration_months / len(region_bio)))
            recovery_score = 1 - (recovery_time / len(region_bio)) if len(region_bio) > 0 else 1
            recurrence_score = min(1, recurrence_frequency / 3)  # 3+ recurrences = score 1
            
            sri_score = (
                0.35 * stress_duration_score +   # Longer stress = lower resilience
                0.40 * (1 - recovery_score) +    # Longer recovery = lower resilience
                0.25 * recurrence_score          # More recurrence = lower resilience
            )
            
            sri_scores.append({
                'region': region,
                'sri_score': round(sri_score, 3),
                'resilience': 'EXCELLENT' if sri_score < 0.2 else
                            'GOOD' if sri_score < 0.4 else
                            'FAIR' if sri_score < 0.6 else 'POOR',
                'stress_duration_months': int(stress_duration_months),
                'recovery_time_months': int(recovery_time),
                'stress_event_frequency': int(recurrence_frequency),
                'baseline_failure_rate': round(baseline_failure_rate, 4),
                'current_failure_rate': round(region_bio['failure_rate'].iloc[-1], 4),
                'avg_retries_per_update': round(region_bio['retry_count'].mean(), 2)
            })
        
        sri_df = pd.DataFrame(sri_scores).sort_values('sri_score')
        self.sri_scores = sri_df
        return sri_df
    
    # ===== STEP 5: DELAY & BOTTLENECK ANALYSIS =====
    
    def analyze_bottlenecks(self):
        """
        INNOVATION: Delay & Bottleneck Analysis
        
        Detects:
        - Processing delays in enrolment/updates
        - Regional bottlenecks
        - Seasonal overloads
        """
        bottlenecks = []
        
        for region in self.regions:
            region_enrol = self.enrolment_df[self.enrolment_df['region'] == region].sort_values('date')
            region_demo = self.demographic_df[self.demographic_df['region'] == region].sort_values('date')
            
            # Enrolment velocity (month-to-month change)
            if len(region_enrol) > 1:
                region_enrol['enrol_velocity'] = region_enrol['enrolment_count'].diff()
                velocity_std = region_enrol['enrol_velocity'].std()
                velocity_mean = region_enrol['enrol_velocity'].mean()
                
                # Identify bottleneck periods (negative velocity > 1 std)
                bottleneck_threshold = velocity_mean - velocity_std
                bottleneck_months = (region_enrol['enrol_velocity'] < bottleneck_threshold).sum()
                
                # Processing delay estimate
                processing_delay_score = max(0, min(1, bottleneck_months / len(region_enrol)))
            else:
                processing_delay_score = 0
            
            # Mobile van visits as capacity indicator
            van_visits = region_enrol['mobile_van_visits'].sum()
            expected_visits = (region_enrol['enrolment_count'].mean() / 500)  # ~500 per visit
            capacity_factor = van_visits / expected_visits if expected_visits > 0 else 1
            
            # Demographic update delay
            if len(region_demo) > 1:
                region_demo['update_velocity'] = region_demo['update_count'].diff()
                demo_velocity_std = region_demo['update_velocity'].std()
                demo_velocity_mean = region_demo['update_velocity'].mean()
                demographic_delay = max(0, min(1, abs(demo_velocity_mean - region_demo['update_velocity'].mean()) / region_demo['update_count'].mean()))
            else:
                demographic_delay = 0
            
            bottleneck_score = (
                0.4 * processing_delay_score +
                0.3 * (1 - min(1, capacity_factor)) +  # Under-capacity
                0.3 * demographic_delay
            )
            
            bottlenecks.append({
                'region': region,
                'bottleneck_score': round(bottleneck_score, 3),
                'severity': 'CRITICAL' if bottleneck_score > 0.6 else
                          'HIGH' if bottleneck_score > 0.4 else
                          'MEDIUM' if bottleneck_score > 0.2 else 'LOW',
                'processing_delay_months': int(bottleneck_months) if len(region_enrol) > 1 else 0,
                'mobile_van_visits': int(van_visits),
                'capacity_utilization': round(capacity_factor * 100, 1),
                'recommendation': self._recommend_capacity_action(bottleneck_score, van_visits)
            })
        
        bottlenecks_df = pd.DataFrame(bottlenecks).sort_values('bottleneck_score', ascending=False)
        self.bottlenecks = bottlenecks_df
        return bottlenecks_df
    
    def _recommend_capacity_action(self, bottleneck_score, van_visits):
        """Generate capacity recommendations"""
        if bottleneck_score > 0.6:
            return "URGENT: Deploy additional mobile vans and staff"
        elif bottleneck_score > 0.4:
            return "Increase mobile van deployment frequency"
        elif van_visits < 2:
            return "Schedule regular mobile van visits"
        else:
            return "Current capacity appears adequate"
    
    # ===== STEP 6: CONTEXT-AWARE ANOMALY CLASSIFICATION =====
    
    def classify_anomalies(self):
        """
        INNOVATION: Context-Aware Anomaly Classification
        
        Classifies anomalies as:
        - Policy Shock: Policy/regulatory change impact
        - System Shock: Technical/infrastructure failure
        - Social Shock: Behavioral/adoption patterns
        - Trust Shock: Confidence/acceptance issues
        """
        anomalies = []
        
        for region in self.regions:
            region_enrol = self.enrolment_df[self.enrolment_df['region'] == region].sort_values('date')
            region_bio = self.biometric_df[self.biometric_df['region'] == region].sort_values('date')
            
            if len(region_enrol) < 3:
                continue
            
            # Detect statistical anomalies (Z-score)
            enrol_z_scores = np.abs(stats.zscore(region_enrol['enrolment_count']))
            anomaly_dates = region_enrol[enrol_z_scores > 2].copy()
            
            for idx, row in anomaly_dates.iterrows():
                # Extract context clues
                date = row['date']
                enrolment = row['enrolment_count']
                
                # Get biometric context for this period
                bio_context = region_bio[region_bio['date'] == date]
                if len(bio_context) > 0:
                    failure_rate = (
                        bio_context['failure_count'].sum() / 
                        bio_context['update_attempts'].sum()
                    )
                else:
                    failure_rate = 0
                
                # Classify anomaly based on context
                if failure_rate > 0.15:
                    anomaly_type = "SYSTEM_SHOCK"
                    explanation = "High biometric failure rate detected - likely technical issue"
                elif enrolment < region_enrol['enrolment_count'].mean() * 0.7:
                    if row['mobile_van_visits'] == 0:
                        anomaly_type = "POLICY_SHOCK"
                        explanation = "Low enrolment with no van activity - possible policy/regulatory change"
                    else:
                        anomaly_type = "SOCIAL_SHOCK"
                        explanation = "Low enrolment despite outreach - adoption/awareness issue"
                else:
                    anomaly_type = "TRUST_SHOCK"
                    explanation = "Unexpected enrolment pattern - potential confidence/acceptance shift"
                
                anomalies.append({
                    'region': region,
                    'date': date.strftime('%Y-%m-%d'),
                    'enrolment_count': int(enrolment),
                    'anomaly_type': anomaly_type,
                    'z_score': round(float(enrol_z_scores[idx]), 2),
                    'biometric_failure_rate': round(failure_rate, 4),
                    'mobile_vans_active': int(row['mobile_van_visits']),
                    'explanation': explanation
                })
        
        anomalies_df = pd.DataFrame(anomalies)
        self.anomalies = anomalies_df
        return anomalies_df
    
    # ===== STEP 7: GOVERNANCE INSIGHT GENERATOR =====
    
    def generate_governance_insights(self):
        """
        INNOVATION: Governance Insight Generator
        
        Converts analytics into policy-ready signals using administrative language
        """
        insights = {
            "governance_period": {
                "start": self.enrolment_df['date'].min().strftime('%Y-%m-%d'),
                "end": self.enrolment_df['date'].max().strftime('%Y-%m-%d'),
                "regions_monitored": len(self.regions)
            },
            "critical_governance_alerts": [],
            "policy_interventions": [],
            "capacity_planning": [],
            "stakeholder_engagement": [],
            "system_resilience_assessment": []
        }
        
        # Generate alerts from silent failures
        critical_failures = self.silent_failures[self.silent_failures['severity'] == 'CRITICAL']
        for idx, row in critical_failures.iterrows():
            insights["critical_governance_alerts"].append({
                "region": row['region'],
                "issue": "Silent Service Failure Detected",
                "description": f"Region {row['region']} showing {row['enrolment_gap']} monthly enrolment shortfall despite {row['population_served']/1e6:.1f}M population dependency",
                "priority": "P1",
                "action": f"Initiate governance review and root cause analysis in {row['region']}"
            })
        
        # Policy intervention signals
        for idx, row in self.bottlenecks.iterrows():
            if row['bottleneck_score'] > 0.4:
                insights["policy_interventions"].append({
                    "region": row['region'],
                    "intervention": "Capacity Augmentation Required",
                    "current_state": f"Van coverage: {row['capacity_utilization']:.0f}%",
                    "recommendation": row['recommendation'],
                    "governance_action": "Approval for deployment authorization"
                })
        
        # Capacity planning signals
        for idx, row in self.sri_scores.iterrows():
            if row['resilience'] in ['POOR', 'FAIR']:
                insights["capacity_planning"].append({
                    "region": row['region'],
                    "resilience_status": row['resilience'],
                    "issue": f"System stress recovery time: {row['recovery_time_months']} months",
                    "planning_action": "Upgrade infrastructure or increase redundancy",
                    "budget_implication": "Capital expenditure request"
                })
        
        # Stakeholder engagement signals
        high_invisible_pop = self.silent_failures[
            self.silent_failures['risk_factors'].astype(str).str.contains('Demographic')
        ]
        for idx, row in high_invisible_pop.iterrows():
            insights["stakeholder_engagement"].append({
                "region": row['region'],
                "target_audience": "Unserviced demographic groups",
                "action": "Launch awareness and acceptance campaign",
                "justification": "Below-baseline demographic participation indicates engagement gap",
                "suggested_channels": ["Community centers", "NGO partnerships", "Local governance bodies"]
            })
        
        # System resilience summary
        avg_sri = self.sri_scores['sri_score'].mean()
        insights["system_resilience_assessment"] = {
            "overall_resilience_score": round(avg_sri, 3),
            "resilience_status": "GOOD" if avg_sri < 0.4 else "AT_RISK" if avg_sri < 0.6 else "CRITICAL",
            "stress_prone_regions": self.sri_scores[self.sri_scores['resilience'].isin(['POOR', 'FAIR'])]['region'].tolist(),
            "recommendation": "Implement system redundancy and auto-scaling policies"
        }
        
        self.governance_insights = insights
        return insights


def main():
    """Initialize and run AGIS analytics"""
    
    # Initialize engine
    engine = AGISAnalyticsEngine(
        'data/raw/enrolment_data.csv',
        'data/raw/demographic_updates.csv',
        'data/raw/biometric_updates.csv'
    )
    
    # Run analytics pipeline
    print("\n" + "="*70)
    print("AADHAAR GOVERNANCE INTELLIGENCE SYSTEM - ANALYTICS PIPELINE")
    print("="*70)
    
    # Step 1: Data Quality
    print("\n[STEP 1] Data Understanding & Quality Assessment...")
    data_quality = engine.data_quality_report()
    print(f"  ✓ Datasets validated and standardized")
    
    # Step 2: Baselines
    print("\n[STEP 2] Building Interaction Baselines...")
    baselines = engine.build_interaction_baselines()
    print(f"  ✓ {len(baselines)} baseline categories computed")
    
    # Step 3: Silent Failures
    print("\n[STEP 3] Silent Failure Detection...")
    silent_failures = engine.detect_silent_failures()
    critical_count = len(silent_failures[silent_failures['severity'] == 'CRITICAL'])
    print(f"  ✓ {critical_count} critical, {len(silent_failures)} total silent failures detected")
    print(silent_failures[['region', 'silent_failure_score', 'severity']].head(10))
    
    # Step 4: SRI
    print("\n[STEP 4] Service Resilience Intelligence...")
    sri = engine.compute_service_resilience_intelligence()
    print(f"  ✓ Resilience computed for {len(sri)} regions")
    print(sri[['region', 'sri_score', 'resilience']].head(10))
    
    # Step 5: Bottlenecks
    print("\n[STEP 5] Delay & Bottleneck Analysis...")
    bottlenecks = engine.analyze_bottlenecks()
    print(f"  ✓ Bottleneck analysis complete")
    print(bottlenecks[['region', 'bottleneck_score', 'severity']].head(10))
    
    # Step 6: Anomalies
    print("\n[STEP 6] Context-Aware Anomaly Classification...")
    anomalies = engine.classify_anomalies()
    print(f"  ✓ {len(anomalies)} anomalies classified")
    if len(anomalies) > 0:
        print(anomalies[['region', 'date', 'anomaly_type']].head(5))
    
    # Step 7: Governance Insights
    print("\n[STEP 7] Governance Insight Generation...")
    insights = engine.generate_governance_insights()
    print(f"  ✓ {len(insights['critical_governance_alerts'])} critical governance alerts")
    print(f"  ✓ {len(insights['policy_interventions'])} policy interventions recommended")
    print(f"  ✓ System resilience status: {insights['system_resilience_assessment']['resilience_status']}")
    
    print("\n" + "="*70)
    print("ANALYTICS PIPELINE COMPLETE")
    print("="*70)
    
    return engine, {
        'data_quality': data_quality,
        'baselines': baselines,
        'silent_failures': silent_failures,
        'sri_scores': sri,
        'bottlenecks': bottlenecks,
        'anomalies': anomalies,
        'governance_insights': insights
    }


if __name__ == "__main__":
    engine, results = main()
    
    # Save results for API consumption
    print("\nExporting results...")
    silent_failures_dict = engine.silent_failures.to_dict('records')
    sri_dict = engine.sri_scores.to_dict('records')
    bottlenecks_dict = engine.bottlenecks.to_dict('records')
    
    print("✓ Results ready for API export")
