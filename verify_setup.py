#!/usr/bin/env python3
"""
AGIS Quick Start & Verification Script
Validates system setup and runs sample analytics
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Verify Python 3.8+"""
    print("✓ Checking Python version...")
    if sys.version_info < (3, 8):
        print(f"  ✗ Python 3.8+ required, found {sys.version}")
        return False
    print(f"  ✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def check_directories():
    """Verify project structure"""
    print("\n✓ Checking project structure...")
    required = [
        'data/raw/enrolment_data.csv',
        'data/raw/demographic_updates.csv', 
        'data/raw/biometric_updates.csv',
        'backend/agis_engine.py',
        'backend/flask_api.py',
        'frontend/package.json'
    ]
    
    for path in required:
        if Path(path).exists():
            print(f"  ✓ {path}")
        else:
            print(f"  ✗ {path} NOT FOUND")
            return False
    return True

def check_dependencies():
    """Check if required packages are installed"""
    print("\n✓ Checking Python dependencies...")
    
    required = [
        'pandas',
        'numpy',
        'sklearn',
        'scipy',
        'flask',
        'flask_cors'
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} - INSTALL: pip install -r backend/requirements.txt")
            missing.append(package)
    
    return len(missing) == 0

def test_analytics_engine():
    """Quick test of analytics engine"""
    print("\n✓ Testing Analytics Engine...")
    
    try:
        os.chdir('backend')
        from agis_engine import AGISAnalyticsEngine
        
        engine = AGISAnalyticsEngine(
            '../data/raw/enrolment_data.csv',
            '../data/raw/demographic_updates.csv',
            '../data/raw/biometric_updates.csv'
        )
        
        print("  ✓ Engine initialized successfully")
        
        # Run analytics
        engine.build_interaction_baselines()
        print("  ✓ Baselines built")
        
        sf = engine.detect_silent_failures()
        print(f"  ✓ Silent failures detected: {len(sf)} regions analyzed")
        
        sri = engine.compute_service_resilience_intelligence()
        print(f"  ✓ Service resilience computed: {len(sri)} regions")
        
        bn = engine.analyze_bottlenecks()
        print(f"  ✓ Bottleneck analysis complete: {len(bn)} regions")
        
        anom = engine.classify_anomalies()
        print(f"  ✓ Anomalies classified: {len(anom)} events detected")
        
        insights = engine.generate_governance_insights()
        print(f"  ✓ Governance insights generated")
        
        os.chdir('..')
        return True
        
    except Exception as e:
        print(f"  ✗ Analytics engine failed: {e}")
        os.chdir('..')
        return False

def verify_data():
    """Quick data validation"""
    print("\n✓ Validating input data...")
    
    try:
        import pandas as pd
        
        enrol = pd.read_csv('data/raw/enrolment_data.csv')
        print(f"  ✓ Enrolment data: {len(enrol)} records, {len(enrol.columns)} columns")
        
        demo = pd.read_csv('data/raw/demographic_updates.csv')
        print(f"  ✓ Demographic data: {len(demo)} records, {len(demo.columns)} columns")
        
        bio = pd.read_csv('data/raw/biometric_updates.csv')
        print(f"  ✓ Biometric data: {len(bio)} records, {len(bio.columns)} columns")
        
        return True
    except Exception as e:
        print(f"  ✗ Data validation failed: {e}")
        return False

def main():
    """Run all checks"""
    print("="*70)
    print("AGIS - Aadhaar Governance Intelligence System")
    print("Quick Start & Verification")
    print("="*70)
    
    checks = [
        ("Python Version", check_python_version),
        ("Project Structure", check_directories),
        ("Input Data", verify_data),
        ("Python Dependencies", check_dependencies),
        ("Analytics Engine", test_analytics_engine),
    ]
    
    results = []
    for name, check_fn in checks:
        try:
            result = check_fn()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ {name} check failed: {e}")
            results.append((name, False))
    
    print("\n" + "="*70)
    print("VERIFICATION SUMMARY")
    print("="*70)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
    
    all_pass = all(result for _, result in results)
    
    if all_pass:
        print("\n" + "="*70)
        print("🎉 ALL CHECKS PASSED!")
        print("="*70)
        print("\nNext Steps:")
        print("  1. Start Backend:")
        print("     cd backend && python flask_api.py")
        print("\n  2. Start Frontend (in another terminal):")
        print("     cd frontend && npm install && npm start")
        print("\n  3. Open Dashboard:")
        print("     http://localhost:3000")
        print("\n  4. Test API:")
        print("     curl http://localhost:5000/api/dashboard-summary")
        print("\n" + "="*70)
    else:
        print("\n⚠️  SOME CHECKS FAILED")
        print("Please fix issues above and run again")
        sys.exit(1)

if __name__ == "__main__":
    main()
