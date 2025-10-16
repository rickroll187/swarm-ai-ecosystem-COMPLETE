import asyncio
import time
import psutil
import platform
import json
from datetime import datetime
from pathlib import Path

class GuardianlessGuardianAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id
        self.type = "GuardianlessGuardian"
        self.alerts = []
        self.last_report = None

    async def monitor_system(self):
        usage = {
            "cpu": psutil.cpu_percent(interval=1),
            "memory": psutil.virtual_memory().percent,
            "disk": psutil.disk_usage("/").percent,
            "uptime": time.time() - psutil.boot_time(),
        }
        if usage["cpu"] > 90 or usage["memory"] > 90:
            self.alerts.append({
                "timestamp": datetime.now().isoformat(),
                "type": "RESOURCE_OVERLOAD",
                "data": usage
            })
        self.last_report = usage
        return usage

    async def run(self):
        print(f"[{self.type}] Initializing Guardian Agent...")
        system = platform.uname()
        print(f"[{self.type}] Platform: {system.system} {system.release} ({system.node})")
        for i in range(3):
            status = await self.monitor_system()
            print(f"[{self.type}] Status {i+1}: CPU={status['cpu']}% MEM={status['memory']}%")
            await asyncio.sleep(1)
        report_file = Path("logs/guardian_report.json")
        report_file.parent.mkdir(exist_ok=True)
        json.dump(self.alerts or [{"status": "stable"}], open(report_file, "w"), indent=2)
        print(f"[{self.type}] Report saved to {report_file}")
        return {"status": "ok", "alerts": len(self.alerts)}
