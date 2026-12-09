"""
RoadCare - Three Portals Concurrent Launcher
============================================
Launches all three independent portals concurrently:
1. Citizen User Portal       -> http://127.0.0.1:5001
2. Municipal Admin Portal     -> http://127.0.0.1:5002 (admin / admin123)
3. Roadways Department Portal -> http://127.0.0.1:5003 (roadways / roadways123)
"""

import os
import sys
import time
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def start_portals():
    print("=" * 75)
    print("  AI-BASED ROAD DAMAGE DETECTION AND REPORTING SYSTEM (ROADCARE)")
    print("  LAUNCHING THREE INDEPENDENT PORTALS CONCURRENTLY")
    print("=" * 75)
    print("  [1] Citizen User Portal:        http://127.0.0.1:5001")
    print("  [2] Municipal Admin Portal:     http://127.0.0.1:5002 (admin / admin123)")
    print("  [3] Roadways Department Portal: http://127.0.0.1:5003 (roadways / roadways123)")
    print("=" * 75)
    print("  Press Ctrl+C at any time in this window to stop all three servers.\n")

    user_cmd = [sys.executable, os.path.join(BASE_DIR, "run_user.py")]
    admin_cmd = [sys.executable, os.path.join(BASE_DIR, "run_admin.py")]
    agency_cmd = [sys.executable, os.path.join(BASE_DIR, "run_agency.py")]

    procs = []
    try:
        procs.append(subprocess.Popen(user_cmd, cwd=BASE_DIR))
        time.sleep(1)
        procs.append(subprocess.Popen(admin_cmd, cwd=BASE_DIR))
        time.sleep(1)
        procs.append(subprocess.Popen(agency_cmd, cwd=BASE_DIR))

        while True:
            time.sleep(1)
            for p in procs:
                if p.poll() is not None:
                    # One of the processes terminated
                    break
    except KeyboardInterrupt:
        print("\n[Shutting down all three portal servers...]")
    finally:
        for p in procs:
            if p.poll() is None:
                p.terminate()
        print("[All portal servers stopped successfully.]")

if __name__ == '__main__':
    start_portals()
