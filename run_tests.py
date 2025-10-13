#!/usr/bin/env python3
"""Quick test runner."""
import subprocess
import sys

tests = [
    ("Swarm Director", "python core/swarm_director.py --consent --mode dryrun --task 'Test'"),
    ("All Agents", "python examples/test_all_agents.py"),
    ("All Integrations", "python examples/test_integrations.py"),
    ("Full Workflow", "python examples/full_workflow.py"),
]

print("\n" + "="*70)
print("🧪 RUNNING ALL TESTS")
print("="*70 + "\n")

for name, cmd in tests:
    print(f"Testing: {name}")
    result = subprocess.run(cmd, shell=True, capture_output=False)
    if result.returncode != 0:
        print(f"❌ {name} failed")
        sys.exit(1)
    print(f"✅ {name} passed\n")

print("="*70)
print("✅ ALL TESTS PASSED!")
print("="*70 + "\n")
