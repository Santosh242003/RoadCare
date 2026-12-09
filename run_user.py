import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.join(BASE_DIR, 'RoadDamageProject_Final')

if __name__ == '__main__':
    os.chdir(PROJECT_DIR)
    if PROJECT_DIR not in sys.path:
        sys.path.insert(0, PROJECT_DIR)
    from app_user import app
    from config import PORT_USER
    print('='*70)
    print('  ROADCARE: CITIZEN ROAD DAMAGE REPORTING PORTAL')
    print(f'  URL: http://127.0.0.1:{PORT_USER}')
    print('='*70)
    app.run(host='127.0.0.1', port=PORT_USER, debug=True)
