import requests
import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class TelegramNotifierAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "TelegramNotifier")
        self.token = self.get_env('TELEGRAM_BOT_TOKEN')
        self.chat_id = self.get_env('TELEGRAM_CHAT_ID')
        self.alerts_sent = 0
    
    async def run(self):
        await self.broadcast("Telegram notifier ready", "start")
        await asyncio.sleep(15)
        return self.alerts_sent
    
    async def on_alert_received(self, msg):
        content = msg['content']
        
        if "opportunities" in content:
            opps = content["opportunities"]
            message = f"🚨 ARBITRAGE ALERT\n\n"
            message += f"Found {len(opps)} opportunities:\n\n"
            
            for opp in opps[:3]:
                message += f"💰 {opp['symbol']}\n"
                message += f"Buy: {opp['buy']}\n"
                message += f"Sell: {opp['sell']}\n"
                message += f"Profit: {opp['profit']}%\n\n"
            
            await self.send_telegram(message)
        
        elif "integrated_projects" in content:
            count = content["integrated_projects"]
            message = f"✅ INTEGRATION COMPLETE\n\n"
            message += f"Successfully integrated {count} projects into ecosystem!"
            await self.send_telegram(message)
    
    async def send_telegram(self, message):
        if not self.token or not self.chat_id:
            print(f"[{self.type}] Telegram not configured (set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID)")
            return
        
        url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        try:
            resp = await asyncio.to_thread(
                requests.post,
                url,
                json={"chat_id": self.chat_id, "text": message},
                timeout=5
            )
            if resp.status_code == 200:
                print(f"[{self.type}] ✓ Telegram alert sent!")
                self.alerts_sent += 1
            else:
                print(f"[{self.type}] Telegram failed: {resp.status_code}")
        except Exception as e:
            print(f"[{self.type}] Telegram error: {str(e)[:50]}")
