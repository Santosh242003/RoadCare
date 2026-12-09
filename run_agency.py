import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.join(BASE_DIR, 'RoadDamageProject_Final')

if __name__ == '__main__':
    os.chdir(PROJECT_DIR)
    if PROJECT_DIR not in sys.path:
        sys.path.insert(0, PROJECT_DIR)
    from app_agency import app
    from config import PORT_AGENCY, AGENCY_USERNAME, AGENCY_PASSWORD
    print('='*70)
    print('  ROADCARE: ROADWAYS DEPARTMENT OPERATIONS PORTAL')
    print(f'  URL: http://127.0.0.1:{PORT_AGENCY}')
    print(f'  Demo Credentials: {AGENCY_USERNAME} / {AGENCY_PASSWORD}')
    print('='*70)
    app.run(host='127.0.0.1', port=PORT_AGENCY, debug=True)
