#!/usr/bin/env python3
"""One-click installer for communicating agents"""

import os
import subprocess
import sys

# Install dependencies
print("Installing dependencies...")
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "ccxt", "aiohttp", "web3"])

# Create directories
os.makedirs("projects/safety_security/bug_bounty_hunter", exist_ok=True)
os.makedirs("projects/finance_crypto/arbitrage_scanner", exist_ok=True)
os.makedirs("core/agents", exist_ok=True)
os.makedirs("data", exist_ok=True)

print("Creating agent files...")

# File 1: Base agent
with open("core/agents/base_agent.py", "w", encoding='utf-8') as f:
    f.write("""import asyncio
from typing import Dict, Any, List
from datetime import datetime

class MessageBus:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.messages = []
            cls._instance.agents = {}
        return cls._instance
    
    def register(self, agent_id, callback):
        self.agents[agent_id] = callback
    
    async def send(self, sender, recipient, content, msg_type="info"):
        msg = {"sender": sender, "recipient": recipient, "content": content, 
               "type": msg_type, "time": datetime.now().isoformat()}
        self.messages.append(msg)
        if recipient in self.agents:
            await self.agents[recipient](msg)
        elif recipient == "ALL":
            for aid, cb in self.agents.items():
                if aid != sender:
                    await cb(msg)

class Agent:
    def __init__(self, agent_id):
        self.id = agent_id
        self.bus = MessageBus()
        self.inbox = []
        self.bus.register(agent_id, self.receive)
    
    async def receive(self, msg):
        self.inbox.append(msg)
        print(f"[{self.id}] Got message from {msg['sender']}: {msg['type']}")
    
    async def send(self, to, content, msg_type="info"):
        await self.bus.send(self.id, to, content, msg_type)
    
    async def broadcast(self, content, msg_type="info"):
        await self.send("ALL", content, msg_type)
""")

# File 2: Bug bounty agent
with open("projects/safety_security/bug_bounty_hunter/agent.py", "w", encoding='utf-8') as f:
    f.write("""import asyncio
import aiohttp
import sys
sys.path.append('core/agents')
from base_agent import Agent

class BugBountyAgent(Agent):
    def __init__(self, target):
        super().__init__(f"bug_hunter_{target}")
        self.target = target
        self.findings = []
    
    async def run(self):
        await self.broadcast(f"Scanning {self.target}", "start")
        
        # Find subdomains
        subs = await self.find_subdomains()
        print(f"[{self.id}] Found {len(subs)} subdomains")
        
        if subs:
            await self.send("arbitrage_001", {"subdomains": subs}, "share_data")
        
        # Check vulns
        for sub in subs[:5]:
            vulns = await self.check_vuln(sub)
            if vulns:
                self.findings.extend(vulns)
                await self.broadcast({"vuln": vulns}, "alert")
        
        return self.findings
    
    async def find_subdomains(self):
        try:
            url = f"https://crt.sh/?q=%.{self.target}&output=json"
            async with aiohttp.ClientSession() as s:
                async with s.get(url, timeout=20) as r:
                    if r.status == 200:
                        data = await r.json()
                        return list(set([e.get("name_value","").lower().strip() 
                                       for e in data if "*" not in e.get("name_value","")]))[:10]
        except:
            pass
        return []
    
    async def check_vuln(self, url):
        try:
            async with aiohttp.ClientSession() as s:
                async with s.get(f"https://{url}", timeout=10, ssl=False) as r:
                    missing = []
                    if "X-Frame-Options" not in r.headers:
                        missing.append("X-Frame-Options")
                    if missing:
                        return [{"url": url, "missing": missing}]
        except:
            pass
        return []
""")

# File 3: Arbitrage agent
with open("projects/finance_crypto/arbitrage_scanner/agent.py", "w", encoding='utf-8') as f:
    f.write("""import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from base_agent import Agent

class ArbitrageAgent(Agent):
    def __init__(self):
        super().__init__("arbitrage_001")
        self.exchanges = {
            'binance': ccxt.binance(),
            'kraken': ccxt.kraken()
        }
        self.opps = []
    
    async def run(self, symbols=["BTC/USDT", "ETH/USDT"]):
        await self.broadcast("Starting arbitrage scan", "start")
        
        for symbol in symbols:
            prices = await self.get_prices(symbol)
            opps = self.find_opps(prices, symbol)
            
            if opps:
                self.opps.extend(opps)
                for opp in opps:
                    if opp['profit'] > 2:
                        await self.broadcast({"opp": opp}, "alert")
        
        return self.opps
    
    async def get_prices(self, symbol):
        prices = {}
        for name, ex in self.exchanges.items():
            try:
                t = await asyncio.to_thread(ex.fetch_ticker, symbol)
                prices[name] = {'bid': t['bid'], 'ask': t['ask']}
                print(f"[{self.id}] {name}: ${t['last']:.2f}")
            except:
                pass
        return prices
    
    def find_opps(self, prices, symbol):
        opps = []
        exs = list(prices.keys())
        for i, buy_ex in enumerate(exs):
            for sell_ex in exs[i+1:]:
                if buy_ex in prices and sell_ex in prices:
                    profit = ((prices[sell_ex]['bid'] - prices[buy_ex]['ask']) 
                             / prices[buy_ex]['ask']) * 100
                    if profit > 0.5:
                        opps.append({
                            'symbol': symbol,
                            'buy': buy_ex,
                            'sell': sell_ex,
                            'profit': round(profit, 2)
                        })
        return opps
    
    async def receive(self, msg):
        await super().receive(msg)
        if msg['type'] == "share_data" and "subdomains" in msg['content']:
            print(f"[{self.id}] Got subdomains from bug hunter, analyzing...")
""")

# File 4: Run script
with open("run_swarm.py", "w", encoding='utf-8') as f:
    f.write("""import asyncio
import sys
sys.path.append('projects/safety_security/bug_bounty_hunter')
sys.path.append('projects/finance_crypto/arbitrage_scanner')

from agent import BugBountyAgent
from agent import ArbitrageAgent

async def main():
    print("="*60)
    print("AGENT SWARM - COMMUNICATING AGENTS")
    print("="*60)
    
    # Create agents
    bug_agent = BugBountyAgent("example.com")
    arb_agent = ArbitrageAgent()
    
    # Run concurrently
    results = await asyncio.gather(
        bug_agent.run(),
        arb_agent.run()
    )
    
    print("\\n" + "="*60)
    print("RESULTS:")
    print(f"  Bug Findings: {len(results[0])}")
    print(f"  Arbitrage Opps: {len(results[1])}")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(main())
""")

print("\nDONE!")
print("\nRun: python run_swarm.py")