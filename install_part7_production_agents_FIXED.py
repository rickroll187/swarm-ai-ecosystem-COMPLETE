#!/usr/bin/env python3
import os

print("Installing Part 7: Production Agents...")

# CREATE DIRECTORIES FIRST
os.makedirs("projects/finance_crypto/cross_project_arbitrage", exist_ok=True)
os.makedirs("projects/notifications/notifier", exist_ok=True)

# CROSS-PROJECT ARBITRAGE
arb_code = '''import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class CrossProjectArbitrageAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "CrossProjectArbitrage")
        self.exchanges = {
            'kraken': ccxt.kraken({
                'apiKey': self.get_env('KRAKEN_API_KEY'),
                'secret': self.get_env('KRAKEN_SECRET')
            }),
            'binance': ccxt.binance()
        }
    
    async def run(self):
        await self.broadcast("Arbitrage scanning...", "start")
        opportunities = []
        for symbol in ["BTC/USDT", "ETH/USDT"]:
            prices = await self.get_prices(symbol)
            opps = self.find_opportunities(prices, symbol)
            opportunities.extend(opps)
            if opps:
                await self.broadcast({"opportunities": opps}, "alert")
        self.record_attempt(len(opportunities) > 0)
        return opportunities
    
    async def get_prices(self, symbol):
        prices = {}
        for name, ex in self.exchanges.items():
            try:
                ticker = await asyncio.to_thread(ex.fetch_ticker, symbol)
                prices[name] = {
                    'bid': ticker.get('bid', 0),
                    'ask': ticker.get('ask', 0),
                    'last': ticker.get('last', 0)
                }
                print(f"[{self.type}] {name} {symbol}: ${ticker.get('last', 0):.2f}")
            except Exception as e:
                print(f"[{self.type}] {name} error: {str(e)[:50]}")
        return prices
    
    def find_opportunities(self, prices, symbol):
        opps = []
        exs = list(prices.keys())
        for i, buy_ex in enumerate(exs):
            for sell_ex in exs[i+1:]:
                if buy_ex in prices and sell_ex in prices:
                    buy_ask = prices[buy_ex]['ask']
                    sell_bid = prices[sell_ex]['bid']
                    if buy_ask > 0:
                        profit = ((sell_bid - buy_ask) / buy_ask) * 100
                        if profit > 0.3:
                            opps.append({
                                'symbol': symbol,
                                'buy': buy_ex,
                                'sell': sell_ex,
                                'profit': round(profit, 2)
                            })
        return opps
'''

with open("projects/finance_crypto/cross_project_arbitrage/agent.py", "w", encoding='utf-8') as f:
    f.write(arb_code)

# NOTIFIER AGENT
notifier_code = '''import asyncio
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
'''

with open("projects/notifications/notifier/agent.py", "w", encoding='utf-8') as f:
    f.write(notifier_code)

print("✓ Part 7 complete!")
print("Next: python install_part9_full_orchestrator_FIXED.py")