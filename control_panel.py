#!/usr/bin/env python3
import subprocess
import sys

print("""
╔══════════════════════════════════════════════════════════════╗
║             MASTER CONTROL PANEL                            ║
╚══════════════════════════════════════════════════════════════╝
""")

while True:
    print("="*70)
    print("1. Run Enhanced Ecosystem (24+ coins)")
    print("2. Execute Projects")
    print("3. View Dashboard")
    print("4. Exit")
    
    choice = input("\nChoice [1-4]: ").strip()
    
    if choice == "1":
        subprocess.run([sys.executable, "full_ecosystem_enhanced.py"])
    elif choice == "2":
        subprocess.run([sys.executable, "final_executor.py"])
    elif choice == "3":
        subprocess.run([sys.executable, "dashboard.py"])
    elif choice == "4":
        break
