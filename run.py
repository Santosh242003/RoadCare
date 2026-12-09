import os
import sys
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.join(BASE_DIR, 'RoadDamageProject_Final')

if __name__ == '__main__':
    args = sys.argv[1:]
    if '--all' in args or '-a' in args:
        import run_all
        run_all.start_portals()
        sys.exit(0)
    elif '--user' in args or '-u' in args:
        os.chdir(PROJECT_DIR)
        if PROJECT_DIR not in sys.path:
            sys.path.insert(0, PROJECT_DIR)
        from app_user import app
        from config import PORT_USER
        print(f"Starting Citizen User Portal on http://127.0.0.1:{PORT_USER}")
        app.run(host='127.0.0.1', port=PORT_USER, debug=True)
        sys.exit(0)
    elif '--admin' in args or '-m' in args:
        os.chdir(PROJECT_DIR)
        if PROJECT_DIR not in sys.path:
            sys.path.insert(0, PROJECT_DIR)
        from app_admin import app
        from config import PORT_ADMIN
        print(f"Starting Municipal Admin Portal on http://127.0.0.1:{PORT_ADMIN}")
        app.run(host='127.0.0.1', port=PORT_ADMIN, debug=True)
        sys.exit(0)
    elif '--agency' in args or '-g' in args:
        os.chdir(PROJECT_DIR)
        if PROJECT_DIR not in sys.path:
            sys.path.insert(0, PROJECT_DIR)
        from app_agency import app
        from config import PORT_AGENCY
        print(f"Starting Roadways Department Portal on http://127.0.0.1:{PORT_AGENCY}")
        app.run(host='127.0.0.1', port=PORT_AGENCY, debug=True)
        sys.exit(0)

    print('Starting AI-Based Road Damage Detection and Reporting System...')
    print('='*70)
    print('  AI-BASED ROAD DAMAGE DETECTION AND REPORTING SYSTEM (ROADCARE)')
    print('  To run all three separate portals simultaneously:')
    print('     -> Run: python run_all.py  (or double-click start_all_portals.bat)')
    print('     -> Citizen Portal:         http://127.0.0.1:5001')
    print('     -> Municipal Admin Portal: http://127.0.0.1:5002 (admin / admin123)')
    print('     -> Roadways Agency Portal: http://127.0.0.1:5003 (roadways / roadways123)')
    print('='*70)
    os.chdir(PROJECT_DIR)
    if PROJECT_DIR not in sys.path:
        sys.path.insert(0, PROJECT_DIR)
    from app import app
    app.run(host='127.0.0.1', port=5000, debug=True)
