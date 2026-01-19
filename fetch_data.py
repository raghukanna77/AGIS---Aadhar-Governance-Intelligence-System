import requests
import json

apis = {
    'silent_failures': 'http://127.0.0.1:5000/api/silent-failures',
    'service_resilience': 'http://127.0.0.1:5000/api/service-resilience',
    'bottlenecks': 'http://127.0.0.1:5000/api/bottlenecks',
    'governance_insights': 'http://127.0.0.1:5000/api/governance-insights',
    'dashboard_summary': 'http://127.0.0.1:5000/api/dashboard-summary'
}

for name, url in apis.items():
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        print(f'\n{"="*80}')
        print(f'{name.upper()}')
        print("="*80)
        print(json.dumps(data, indent=2))
    except Exception as e:
        print(f'Error fetching {name}: {e}')
