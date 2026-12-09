import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.join(BASE_DIR, 'RoadDamageProject_Final')

if __name__ == '__main__':
    os.chdir(PROJECT_DIR)
    if PROJECT_DIR not in sys.path:
        sys.path.insert(0, PROJECT_DIR)
    from app_admin import app
    from config import PORT_ADMIN, ADMIN_USERNAME, ADMIN_PASSWORD
    print('='*70)
    print('  ROADCARE: MUNICIPAL AUTHORITY ADMIN PORTAL')
    print(f'  URL: http://127.0.0.1:{PORT_ADMIN}')
    print(f'  Demo Credentials: {ADMIN_USERNAME} / {ADMIN_PASSWORD}')
    print('='*70)
    app.run(host='127.0.0.1', port=PORT_ADMIN, debug=True)
