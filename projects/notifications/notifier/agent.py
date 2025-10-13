import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class NotifierAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "Notifier")
        self.alerts_sent = 0
    
    async def run(self):
        await self.broadcast("Notifier active", "start")
        await asyncio.sleep(10)
        return self.alerts_sent
    
    async def on_alert_received(self, msg):
        content = msg['content']
        if "opportunities" in content:
            opps = content["opportunities"]
            print(f"[{self.type}] ALERT: {len(opps)} OPPORTUNITIES FOUND!")
            for opp in opps[:3]:
                print(f"  PROFIT: {opp['symbol']}: {opp['profit']}%")
            self.alerts_sent += 1
