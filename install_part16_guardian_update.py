#!/usr/bin/env python3
"""
install_part16_guardian_update.py

Creates & injects the Guardianless Guardian agent and patches the ecosystem orchestrator &
control panel. Supports --dry-run and --dry-level for safe simulation.

Usage:
  python install_part16_guardian_update.py [--dry-run] [--dry-level N]

Author: Generated for you
"""

import os
import sys
import argparse
import logging
import json
import traceback

parser = argparse.ArgumentParser(description="Install Part16: Guardian Update")
parser.add_argument('--dry-run', action='store_true', help='Simulate actions without writing files')
parser.add_argument('--dry-level', type=int, default=0, help='Dry run verbosity (0=off,1=basic,2=full)')
args = parser.parse_args()

LOG_PATH = "install_part16_guardian_update.log"
logging.basicConfig(level=logging.INFO, filename=LOG_PATH, filemode='w', encoding='utf-8')
console = logging.StreamHandler()
console.setLevel(logging.INFO)
logging.getLogger('').addHandler(console)

def validate_code(code_str, filename="<string>"):
    """
    Validate Python code by compiling it. Returns (True, None) on success,
    otherwise (False, error_message).
    """
    try:
        compile(code_str, filename, 'exec')
        return True, None
    except SyntaxError as e:
        msg = f"SyntaxError: {e.msg} (line {e.lineno})"
        return False, msg
    except Exception as e:
        return False, str(e)

def safe_write(path, content):
    """
    Writes a file to disk after validation unless dry-run is enabled.
    Logs action and returns True/False.
    """
    ok, err = validate_code(content, path)
    if not ok:
        logging.error(f"Validation failed for {path}: {err}")
        print(f"[!] Validation failed for {path}: {err}")
        return False

    if args.dry_run:
        logging.info(f"DRY RUN: would write {path} ({len(content)} bytes)")
        print(f"Dry run: Would write {len(content)} chars to {path}")
        if args.dry_level >= 2:
            # Write a short simulated preview file to dry_preview directory
            os.makedirs("dry_preview", exist_ok=True)
            preview_path = os.path.join("dry_preview", os.path.basename(path) + ".preview.txt")
            with open(preview_path, "w", encoding="utf-8") as pf:
                pf.write(content[:2000] + ("\n\n...truncated preview...\n" if len(content) > 2000 else "\n"))
            logging.info(f"Dry preview created: {preview_path}")
        return True

    try:
        dirp = os.path.dirname(path)
        if dirp:
            os.makedirs(dirp, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        logging.info(f"Wrote {path}")
        print(f"✅ Wrote {path}")
        return True
    except Exception as e:
        logging.error(f"Error writing {path}: {e}")
        print(f"[!] Error writing {path}: {e}")
        return False

# ------------------------------
# Guardian Agent code
# ------------------------------
guardian_agent_code = r'''#!/usr/bin/env python3
"""
meta_agents/guardianless_guardian/agent.py

GuardianlessGuardianAgent:
- Monitors system health (CPU, memory)
- Checks the message bus for floods
- Emits guardian alerts (broadcast to the ecosystem)
- Persists audit entries to guardian_audit_log.json

This agent expects a minimal UniversalAgent interface:
 - broadcast(payload, channel)
 - type / agent_id fields (inherited)
"""
import asyncio
import json
from datetime import datetime

# psutil is optional; if not present, fallback to mild checks
try:
    import psutil
except Exception:
    psutil = None

# Minimal compatibility import path (Swarm uses core.agents)
try:
    from core.agents.universal_agent import UniversalAgent
except Exception:
    # Provide a very small fallback base class if UniversalAgent isn't available.
    class UniversalAgent:
        def __init__(self, agent_id, name="UniversalAgent"):
            self.agent_id = agent_id
            self.type = name

        async def broadcast(self, payload, channel="system"):
            # fallback: print
            print(f"[{self.type}] broadcast ({channel}): {payload}")

class GuardianlessGuardianAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "GuardianlessGuardian")
        self.alerts = []
        # conservative defaults - tune as needed
        self.rules = {
            "max_cpu": 90,
            "max_memory": 85,
            "max_messages_per_minute": 250,
            "check_interval_seconds": 30
        }
        # ensure audit log present
        try:
            open("guardian_audit_log.json", "a", encoding="utf-8").close()
        except Exception:
            pass

    async def run(self):
        # initial ping
        await self.broadcast({"type": "guardian_start", "msg": "Guardian active"}, "system")
        print(f"[{self.type}] 👁 Guardian started, monitoring every {self.rules['check_interval_seconds']}s")
        try:
            while True:
                await self._check_system_health()
                await self._check_message_bus()
                await asyncio.sleep(self.rules["check_interval_seconds"])
        except asyncio.CancelledError:
            print(f"[{self.type}] Cancelled - shutting down")
        except Exception as e:
            # Log internal errors to audit log
            await self._alert(f"Internal guardian error: {str(e)}")

    async def _check_system_health(self):
        try:
            if psutil:
                cpu = psutil.cpu_percent(interval=0.5)
                mem = psutil.virtual_memory().percent
                if cpu > self.rules["max_cpu"] or mem > self.rules["max_memory"]:
                    await self._alert(f"High system load: CPU {cpu}%, MEM {mem}%")
            else:
                # Simple no-dependency check (coarse)
                await self._maybe_log("psutil not installed; skipping fine-grained system checks")
        except Exception as e:
            await self._alert(f"System health check failed: {str(e)}")

    async def _check_message_bus(self):
        try:
            # try to import a MessageBus if available
            try:
                from core.messaging.message_bus import MessageBus
                bus = MessageBus()
                msg_count = len(bus.messages) if hasattr(bus, "messages") else 0
                if msg_count > self.rules["max_messages_per_minute"]:
                    await self._alert(f"Message flood detected: {msg_count} msgs (threshold {self.rules['max_messages_per_minute']})")
            except Exception:
                # If MessageBus not present, skip with a notice
                await self._maybe_log("MessageBus not available; skipping message flood check")
        except Exception as e:
            await self._alert(f"Message bus check failed: {str(e)}")

    async def _maybe_log(self, msg):
        # optional low-priority logging
        print(f"[{self.type}] {msg}")

    async def _alert(self, message):
        timestamp = datetime.utcnow().isoformat() + "Z"
        payload = {"time": timestamp, "agent": self.type, "message": message}
        print(f"[{self.type}] 🚨 ALERT: {message}")
        # broadcast to ecosystem (best-effort)
        try:
            await self.broadcast({"type": "guardian_alert", "payload": payload}, "alert")
        except Exception:
            # best-effort fallback
            print(f"[{self.type}] (broadcast failed) {payload}")
        # persist audit
        try:
            with open("guardian_audit_log.json", "a", encoding="utf-8") as f:
                f.write(json.dumps(payload) + "\n")
        except Exception as e:
            print(f"[{self.type}] Failed to write audit log: {e}")
        self.alerts.append(payload)
'''

# ------------------------------
# full_ecosystem_enhanced.py content
# ------------------------------
full_ecosystem_code = r'''#!/usr/bin/env python3
"""
full_ecosystem_enhanced.py - v3.1 Guardian-integrated orchestrator

This is a self-contained orchestrator that attempts to import and run registered agents.
It uses safe shutdown handling to avoid ugly tracebacks when Ctrl+C is used.
"""
import asyncio
import importlib.util
import sys
from datetime import datetime

# make sure the runtime can find core packages
sys.path.extend(['core/agents', 'core/messaging', 'core/factory', 'meta_agents', 'projects'])

# Minimal loader helper
def load_agent(path, class_name):
    spec = importlib.util.spec_from_file_location(class_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, class_name)

# Attempt to load agents; if not available, the loader will raise and we'll surface a clear message.
try:
    GuardianlessGuardianAgent = load_agent("meta_agents/guardianless_guardian/agent.py", "GuardianlessGuardianAgent")
except Exception as e:
    GuardianlessGuardianAgent = None
    print("[WARN] Guardian agent not available:", e)

# These next loaders assume your existing project files exist; failure to load is non-fatal.
def try_load(name, path, cls_name):
    try:
        return load_agent(path, cls_name)
    except Exception as e:
        print(f"[WARN] Could not load {name}: {e}")
        return None

DiscoveryMetaAgent = try_load("DiscoveryMeta", "meta_agents/discovery/agent.py", "DiscoveryMetaAgent")
LearnerMetaAgent = try_load("LearnerMeta", "meta_agents/learner/agent.py", "LearnerMetaAgent")
AutoIntegratorAgent = try_load("AutoIntegrator", "meta_agents/integrator/agent.py", "AutoIntegratorAgent")
EnhancedArbitrageAgent = try_load("EnhancedArbitrage", "projects/finance_crypto/enhanced_arbitrage/agent.py", "EnhancedArbitrageAgent")
NotifierAgent = try_load("Notifier", "projects/notifications/notifier/agent.py", "NotifierAgent")
TelegramNotifierAgent = try_load("TelegramNotifier", "projects/notifications/telegram/agent.py", "TelegramNotifierAgent")

# Basic factory/message bus imports - these should exist in your repo
try:
    from message_bus import MessageBus
    from agent_factory import AgentFactory
except Exception:
    # lightweight stubs so file remains runnable for testing
    class MessageBus:
        def __init__(self):
            self.messages = []
        def get_all_agents(self):
            return []
        def save_logs(self):
            pass
    class AgentFactory:
        def __init__(self):
            self._types = {}
        def register_class(self, name, cls):
            self._types[name] = cls
            print(f"[FACTORY] Class registered: {name}")
        def get_available_types(self):
            return list(self._types.keys())

class EnhancedEcosystem:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
        self.generation = 1

    def register_all(self):
        print("[ECOSYSTEM] Registering agents...")
        if GuardianlessGuardianAgent:
            self.factory.register_class("GuardianlessGuardian", GuardianlessGuardianAgent)
        if DiscoveryMetaAgent:
            self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
        if LearnerMetaAgent:
            self.factory.register_class("LearnerMeta", LearnerMetaAgent)
        if AutoIntegratorAgent:
            self.factory.register_class("AutoIntegrator", AutoIntegratorAgent)
        if EnhancedArbitrageAgent:
            self.factory.register_class("EnhancedArbitrage", EnhancedArbitrageAgent)
        if NotifierAgent:
            self.factory.register_class("Notifier", NotifierAgent)
        if TelegramNotifierAgent:
            self.factory.register_class("TelegramNotifier", TelegramNotifierAgent)
        print(f"[ECOSYSTEM] {len(self.factory.get_available_types())} agent types ready")

    async def run_cycle(self):
        print("\\n" + "="*70)
        print(f"ENHANCED ECOSYSTEM - GENERATION {self.generation}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\\n")

        # instantiate only available agent classes
        agents = []
        if GuardianlessGuardianAgent:
            agents.append(GuardianlessGuardianAgent("guardian_001"))
        if DiscoveryMetaAgent:
            agents.append(DiscoveryMetaAgent("discovery_001"))
        if AutoIntegratorAgent:
            agents.append(AutoIntegratorAgent("integrator_001"))
        if LearnerMetaAgent:
            agents.append(LearnerMetaAgent("learner_001"))
        if EnhancedArbitrageAgent:
            agents.append(EnhancedArbitrageAgent("enhanced_arb_001"))
        if NotifierAgent:
            agents.append(NotifierAgent("notifier_001"))
        if TelegramNotifierAgent:
            agents.append(TelegramNotifierAgent("telegram_001"))

        print(f"[ECOSYSTEM] Running {len(agents)} agents...\\n")

        # run all agents concurrently, but protect from agent exceptions
        tasks = []
        for agent in agents:
            try:
                coro = agent.run()
                tasks.append(asyncio.create_task(coro))
            except Exception as e:
                print(f"[ECOSYSTEM] Failed to start {getattr(agent, 'type', str(agent))}: {e}")

        if tasks:
            # run for one cycle: allow agents to run briefly then cancel (agents should be designed to run continuously)
            try:
                # let agents run concurrently for a short "cycle window"
                await asyncio.sleep(2)
            except asyncio.CancelledError:
                pass
            # cancel tasks politely
            for t in tasks:
                t.cancel()
            # await their cancellation results
            await asyncio.gather(*tasks, return_exceptions=True)

        self.generation += 1

        print("\\n" + "="*70)
        print("CYCLE COMPLETE")
        print("="*70)
        try:
            print(f"Generation: {self.generation}")
            print(f"Active Agents: {len(self.bus.get_all_agents())}")
            print(f"Messages: {len(self.bus.messages)}")
            self.bus.save_logs()
        except Exception:
            print("[ECOSYSTEM] bus reporting unavailable")

    async def run_continuous(self, interval_minutes=5):
        print(f"[ECOSYSTEM] Running continuously (every {interval_minutes} min)\\n")
        try:
            while True:
                await self.run_cycle()
                print(f"\\nNext cycle in {interval_minutes} minutes...\\n")
                await asyncio.sleep(interval_minutes * 60)
        except asyncio.CancelledError:
            print("\\n[ECOSYSTEM] Continuous run cancelled by user.")
        except KeyboardInterrupt:
            print("\\n[ECOSYSTEM] Shutdown requested by user.")
        finally:
            print("[ECOSYSTEM] Cleanup complete. Exiting safely.")

async def main():
    banner = r\"\"\"
╔══════════════════════════════════════════════════════════════╗
║       ENHANCED ECOSYSTEM - v3.1 GUARDIAN UPDATE             ║
║  • Added Ethical Guardian Agent                            ║
║  • System self-monitoring + alerting                       ║
║  • Auto-clean shutdown handling                            ║
╚══════════════════════════════════════════════════════════════╝
\"\"\"\n
    print(banner)

    ecosystem = EnhancedEcosystem()
    ecosystem.register_all()
    choice = input("\\nRun (1) Once or (2) Continuously? [1/2]: ").strip()
    if choice == "2":
        interval = input("Cycle interval in minutes [default 5]: ").strip()
        interval = int(interval) if interval else 5
        await ecosystem.run_continuous(interval_minutes=interval)
    else:
        await ecosystem.run_cycle()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(\"\\n[MAIN] Received KeyboardInterrupt - exiting.\")
'''

# ------------------------------
# control_panel.py content
# ------------------------------
control_panel_code = r'''#!/usr/bin/env python3
"""
control_panel.py - Master Control Panel v3.1
"""
import subprocess
import sys
import os

def run(cmd_list):
    subprocess.run([sys.executable] + cmd_list)

MENU = r"""
╔══════════════════════════════════════════════════════════════╗
║             MASTER CONTROL PANEL - v3.1                     ║
╚══════════════════════════════════════════════════════════════╝
"""

def main():
    print(MENU)
    while True:
        print("="*70)
        print("1. Run Enhanced Ecosystem (Guardian Integrated)")
        print("2. Execute Projects (Final Executor)")
        print("3. View Dashboard (Future GUI)")
        print("4. Exit")

        choice = input("\\nChoice [1-4]: ").strip()
        if choice == "1":
            run(["full_ecosystem_enhanced.py"])
        elif choice == "2":
            run(["final_executor.py"])
        elif choice == "3":
            print("Dashboard GUI will be available in v3.2")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
'''

# ------------------------------
# Write files (or dry-run)
# ------------------------------
all_ok = True
print("Installing Part 16: Guardian Update (dry_run={}, level={})...".format(args.dry_run, args.dry_level))
logging.info("Starting Part 16 install/dry-run")

# Guardian agent
if not safe_write("meta_agents/guardianless_guardian/agent.py", guardian_agent_code):
    all_ok = False

# full orchestrator
if not safe_write("full_ecosystem_enhanced.py", full_ecosystem_code):
    all_ok = False

# control panel
if not safe_write("control_panel.py", control_panel_code):
    all_ok = False

# optional Ollama diagnosis (best-effort)
try:
    if not args.dry_run:
        try:
            import ollama
            with open(LOG_PATH, "r", encoding="utf-8") as lf:
                logs = lf.read()
            prompt = "Check this install log for issues and provide concise suggestions:\n" + logs[:4000]
            try:
                resp = ollama.generate(model="phi3-mini-amd", prompt=prompt)
                logging.info("Ollama diagnosis: " + str(resp.get("response", resp)))
                print("Ollama diagnosis:", resp.get("response", resp))
            except Exception as e:
                logging.info("Ollama generate failed: " + str(e))
        except Exception:
            logging.info("Ollama not available - skipped")
except Exception:
    logging.error("Ollama block failed: " + traceback.format_exc())

print("\n" + "="*70)
if all_ok:
    print("✅ Guardian Update created (or simulated).")
    print("Next steps:")
    if args.dry_run:
        print("  - Inspect dry_preview/ for file previews.")
        print("  - Rerun without --dry-run to write files.")
    else:
        print("  - Run the control panel: python control_panel.py")
else:
    print("❌ Some writes failed. Check the log:", LOG_PATH)

print("="*70)
