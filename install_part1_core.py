#!/usr/bin/env python3
import os
import subprocess
import sys

print("Installing Part 1: Core Infrastructure...")

# Install deps
subprocess.run([sys.executable, "-m", "pip", "install", "-q",
    "ccxt", "aiohttp", "web3", "requests", "pandas", "numpy",
    "scikit-learn", "python-telegram-bot", "python-dotenv", "beautifulsoup4"])

# Create dirs
dirs = [
    "core/agents", "core/messaging", "core/factory", "core/discovery",
    "core/learning", "core/repair", "core/evolution",
    "meta_agents/learner", "meta_agents/evolver", "meta_agents/repairer",
    "meta_agents/discovery", "meta_agents/coordinator",
    "knowledge_base/project_registry", "knowledge_base/learning_history",
    "data/evolution_logs", "data/repair_logs", "data/learning_metrics",
    "projects/finance_crypto/cross_project_arbitrage"
]
for d in dirs:
    os.makedirs(d, exist_ok=True)

# .env
with open(".env", "w") as f:
    f.write("ALPHA_VANTAGE_KEY=PWJJBQMPJILQ5QI7\n")
    f.write("KRAKEN_API_KEY=x4VdvSYW1cvszwVxU5YDbFZjpipUiFdPRGMxJTOoMWHWMjSHZa8JDC+4\n")
    f.write("KRAKEN_SECRET=yFugBtIOyeO/oSeThBUv5BKoBlIXykKb55i9px3oKehyTCxJiTZM7XZP0p4vSodXXszWVjx5IQo/SOf4srOUuQ==\n")
    f.write("GEMINI_API_KEY=master-x5IJkSauFc0m1Bx4k45x\n")
    f.write("GEMINI_SECRET=2XwPBFzufgPW9q35eQaH9QzQemhi\n")
    f.write("TELEGRAM_BOT_TOKEN=7919111471:AAEp-ARxhqU5yQhDArcVPKlaSbLBVfT9Xyw\n")
    f.write("TELEGRAM_CHAT_ID=2675713538\n")

print("✓ Part 1 complete!")
print("Next: python install_part2_messaging.py")