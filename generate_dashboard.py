#!/usr/bin/env python3
"""Generate and update the Techboost Command Center dashboard."""
import json
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

DASHBOARD_DIR = Path(__file__).parent
TASKS_SOURCE = Path("/Users/rara/clawd/trading/tasks.json")

def main():
    print("=" * 60)
    print("TECHBOOST COMMAND CENTER - Dashboard Generator")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)
    
    # Copy latest tasks
    if TASKS_SOURCE.exists():
        shutil.copy(TASKS_SOURCE, DASHBOARD_DIR / "tasks.json")
        print("✓ Copied latest tasks.json")
    
    # Load and summarize
    with open(DASHBOARD_DIR / "tasks.json") as f:
        tasks = json.load(f)
    
    status_counts = {}
    for t in tasks:
        s = t.get('status', 'Unknown')
        status_counts[s] = status_counts.get(s, 0) + 1
    
    print(f"\nTask Summary:")
    for status, count in sorted(status_counts.items()):
        print(f"  {status}: {count}")
    
    # Git operations
    try:
        subprocess.run(['git', 'add', '.'], cwd=DASHBOARD_DIR, check=True)
        subprocess.run(['git', 'commit', '-m', f'Update dashboard {datetime.now().strftime("%Y-%m-%d %H:%M")}'], 
                      cwd=DASHBOARD_DIR, capture_output=True)
        result = subprocess.run(['git', 'push'], cwd=DASHBOARD_DIR, capture_output=True, text=True)
        if result.returncode == 0:
            print("\n✓ Pushed to GitHub")
        else:
            print(f"\n⚠ Git push: {result.stderr}")
    except Exception as e:
        print(f"\n⚠ Git operations: {e}")
    
    print("\n✓ Dashboard updated!")
    print("URL: https://llctechboost.github.io/command-center/")

if __name__ == "__main__":
    main()
