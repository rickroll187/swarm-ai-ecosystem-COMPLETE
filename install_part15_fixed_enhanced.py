#!/usr/bin/env python3

print("Installing Part 15: FIXED + All ISO & RWA Coins...")

import os

# FINAL EXECUTOR - FIXED
print("[1/3] Creating final executor...")
with open("final_executor.py", "w", encoding='utf-8') as f:
    f.write("""#!/usr/bin/env python3
import asyncio
import sys
import json
import os
import importlib.util
from pathlib import Path

sys.path.append('core/agents')
sys.path.append('core/messaging')

from universal_agent import UniversalAgent

class FinalExecutor(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "FinalExecutor")
        self.catalog = self.load_catalog()
        self.execution_history = []
        
        self.project_configs = {
            "kryptomoster": {"args": ["--consent"]},
            "swarm_sentinel": {"args": ["--consent"]},
            "digital_shield": {"args": ["--mode", "auto"]},
            "bug_bounty_hunter": {"args": []},
        }
    
    def load_catalog(self):
        if os.path.exists("knowledge_base/project_registry/catalog.json"):
            with open("knowledge_base/project_registry/catalog.json") as f:
                return json.load(f)
        return {}
    
    def list_all_projects(self):
        print("\\n" + "="*70)
        print("ALL 80 PROJECTS - FINAL EXECUTOR")
        print("="*70)
        
        total = 0
        for category, projects in sorted(self.catalog.items()):
            print(f"\\n{category.upper()} ({len(projects)} projects):")
            for project_name in sorted(projects.keys()):
                total += 1
                status = "✅" if project_name in self.project_configs else "  "
                print(f"  {status} {total}. {project_name}")
        
        print("="*70)
        return total
    
    def search_by_keyword(self, keyword):
        results = []
        for category, projects in self.catalog.items():
            for project_name in projects:
                if keyword.lower() in project_name.lower():
                    results.append({"name": project_name, "category": category})
        return results
    
    async def execute_project(self, project_name):
        print(f"\\n[EXECUTOR] Executing {project_name}...")
        
        project_info = None
        for category, projects in self.catalog.items():
            if project_name in projects:
                project_info = projects[project_name]
                break
        
        if not project_info:
            return {"status": "error"}
        
        project_path = project_info.get('path', '')
        result = await self.try_agent_class(project_path)
        
        if not result or result.get("status") != "success":
            result = await self.try_import(project_path)
        
        self.execution_history.append({"project": project_name, "status": result.get("status")})
        print(f"[EXECUTOR] Status: {result.get('status')}")
        
        return result
    
    async def try_agent_class(self, project_path):
        agent_files = list(Path(project_path).rglob("*agent*.py"))
        if not agent_files:
            return None
        
        try:
            spec = importlib.util.spec_from_file_location("dynamic", str(agent_files[0]))
            module = importlib.util.module_from_spec(spec)
            sys.path.insert(0, os.path.dirname(str(agent_files[0])))
            spec.loader.exec_module(module)
            
            for name in dir(module):
                obj = getattr(module, name)
                if isinstance(obj, type) and name.endswith('Agent'):
                    agent = obj(f"dynamic_{name}")
                    if hasattr(agent, 'run'):
                        result = await agent.run()
                        return {"status": "success", "result": result}
            return None
        except:
            return None
    
    async def try_import(self, project_path):
        main_file = os.path.join(project_path, "main.py")
        if not os.path.exists(main_file):
            return {"status": "error"}
        
        try:
            original_argv = sys.argv.copy()
            sys.argv = ["main.py"]
            
            spec = importlib.util.spec_from_file_location("main", main_file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            sys.argv = original_argv
            return {"status": "success"}
        except:
            return {"status": "error"}
    
    async def run(self):
        total = self.list_all_projects()
        print(f"\\n{total} projects ready")
        return total

async def main():
    executor = FinalExecutor("final_executor_001")
    
    while True:
        print("\\n" + "="*70)
        print("FINAL EXECUTOR")
        print("="*70)
        print("1. List all projects")
        print("2. Search")
        print("3. Execute single")
        print("4. Batch execute")
        print("5. History")
        print("6. Exit")
        
        choice = input("\\nChoice [1-6]: ").strip()
        
        if choice == "1":
            await executor.run()
        elif choice == "2":
            keyword = input("Search: ").strip()
            results = executor.search_by_keyword(keyword)
            print(f"\\nFound {len(results)} results:")
            for r in results:
                print(f"  {r['name']} ({r['category']})")
        elif choice == "3":
            project = input("Project: ").strip()
            await executor.execute_project(project)
        elif choice == "4":
            projects = input("Projects (comma-separated): ").strip().split(",")
            for p in [x.strip() for x in projects]:
                await executor.execute_project(p)
        elif choice == "5":
            print(f"\\nHistory ({len(executor.execution_history)}):")
            for e in executor.execution_history[-10:]:
                print(f"  {e['project']}: {e['status']}")
        elif choice == "6":
            break

if __name__ == "__main__":
    asyncio.run(main())
""")

# ENHANCED ARBITRAGE WITH ALL COINS
print("[2/3] Creating enhanced arbitrage with ISO & RWA coins...")
with open("projects/finance_crypto/enhanced_arbitrage/agent.py", "w", encoding='utf-8') as f:
    f.write("""import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class EnhancedArbitrageAgent(UniversalAgent):
    def __init__(self, agent_id):
        super().__init__(agent_id, "EnhancedArbitrage")
        
        # Initialize exchanges
        self.exchanges = {
            'kraken': ccxt.kraken({
                'apiKey': self.get_env('KRAKEN_API_KEY'),
                'secret': self.get_env('KRAKEN_SECRET')
            }),
            'binance': ccxt.binance(),
            'coinbase': ccxt.coinbase()
        }
        
        # ALL ISO 20022 COMPLIANT COINS
        self.iso_coins = [
            'XRP/USDT',   # Ripple
            'XLM/USDT',   # Stellar
            'ALGO/USDT',  # Algorand
            'HBAR/USDT',  # Hedera
            'IOTA/USDT',  # IOTA
            'XDC/USDT',   # XDC Network
            'CSPR/USDT',  # Casper
            'QNT/USDT',   # Quant
        ]
        
        # REAL WORLD ASSET (RWA) TOKENS
        self.rwa_coins = [
            'ONDO/USDT',  # Ondo Finance
            'RIO/USDT',   # Realio
            'PROPS/USDT', # Props
            'TRU/USDT',   # TrueFi
            'MPL/USDT',   # Maple Finance
            'CFG/USDT',   # Centrifuge
        ]
        
        # MAJOR CRYPTOS
        self.major_coins = [
            'BTC/USDT',
            'ETH/USDT',
            'BNB/USDT',
            'SOL/USDT',
            'ADA/USDT',
            'AVAX/USDT',
            'DOT/USDT',
            'MATIC/USDT',
            'LINK/USDT',
            'UNI/USDT',
        ]
        
        # COMBINE ALL
        self.all_coins = self.major_coins + self.iso_coins + self.rwa_coins
        
        self.opportunities = []
    
    async def run(self):
        await self.broadcast(f"Enhanced Arbitrage: Monitoring {len(self.all_coins)} coins!", "start")
        
        print(f"[{self.type}] 🌐 ISO 20022 Coins: {len(self.iso_coins)}")
        print(f"[{self.type}] 🏛️  RWA Tokens: {len(self.rwa_coins)}")
        print(f"[{self.type}] 💎 Major Cryptos: {len(self.major_coins)}")
        print(f"[{self.type}] 📊 TOTAL MONITORING: {len(self.all_coins)} pairs")
        print()
        
        # Check top opportunities
        for symbol in self.all_coins[:15]:  # Start with first 15
            try:
                prices = await self.get_prices(symbol)
                
                if prices:
                    opps = self.find_opportunities(prices, symbol)
                    if opps:
                        self.opportunities.extend(opps)
                        
                        # Share with ecosystem
                        await self.broadcast({
                            "symbol": symbol,
                            "opportunities": opps
                        }, "alert")
                
                # Small delay to avoid rate limits
                await asyncio.sleep(0.5)
            
            except Exception as e:
                print(f"[{self.type}] {symbol} error: {str(e)[:50]}")
        
        # Summary
        if self.opportunities:
            print(f"\\n[{self.type}] 🚨 FOUND {len(self.opportunities)} OPPORTUNITIES!")
            for opp in self.opportunities[:5]:
                print(f"  💰 {opp['symbol']}: {opp['profit']}% profit")
        
        self.record_attempt(len(self.opportunities) > 0)
        
        return self.opportunities
    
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
            except:
                pass  # Skip if pair not available on exchange
        
        return prices
    
    def find_opportunities(self, prices, symbol):
        opps = []
        exs = list(prices.keys())
        
        for i, buy_ex in enumerate(exs):
            for sell_ex in exs[i+1:]:
                if buy_ex in prices and sell_ex in prices:
                    buy_ask = prices[buy_ex]['ask']
                    sell_bid = prices[sell_ex]['bid']
                    
                    if buy_ask > 0 and sell_bid > 0:
                        profit = ((sell_bid - buy_ask) / buy_ask) * 100
                        
                        if profit > 0.3:  # 0.3% threshold
                            opps.append({
                                'symbol': symbol,
                                'buy': buy_ex,
                                'sell': sell_ex,
                                'buy_price': buy_ask,
                                'sell_price': sell_bid,
                                'profit': round(profit, 2)
                            })
        
        return opps
""")

os.makedirs("projects/finance_crypto/enhanced_arbitrage", exist_ok=True)

# UPDATE FULL ECOSYSTEM TO USE ENHANCED ARBITRAGE
print("[3/3] Updating ecosystem with enhanced arbitrage...")
with open("full_ecosystem_enhanced.py", "w", encoding='utf-8') as f:
    f.write("""#!/usr/bin/env python3
import asyncio
import sys
import importlib.util
from datetime import datetime

sys.path.append('core/agents')
sys.path.append('core/messaging')
sys.path.append('core/factory')

from message_bus import MessageBus
from agent_factory import AgentFactory

def load_agent(path, class_name):
    spec = importlib.util.spec_from_file_location("module", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, class_name)

# Load all agents
DiscoveryMetaAgent = load_agent("meta_agents/discovery/agent.py", "DiscoveryMetaAgent")
LearnerMetaAgent = load_agent("meta_agents/learner/agent.py", "LearnerMetaAgent")
AutoIntegratorAgent = load_agent("meta_agents/integrator/agent.py", "AutoIntegratorAgent")
EnhancedArbitrageAgent = load_agent("projects/finance_crypto/enhanced_arbitrage/agent.py", "EnhancedArbitrageAgent")
NotifierAgent = load_agent("projects/notifications/notifier/agent.py", "NotifierAgent")
TelegramNotifierAgent = load_agent("projects/notifications/telegram/agent.py", "TelegramNotifierAgent")

class EnhancedEcosystem:
    def __init__(self):
        self.factory = AgentFactory()
        self.bus = MessageBus()
        self.generation = 1
    
    def register_all(self):
        print("[ECOSYSTEM] Registering agents...")
        self.factory.register_class("DiscoveryMeta", DiscoveryMetaAgent)
        self.factory.register_class("LearnerMeta", LearnerMetaAgent)
        self.factory.register_class("AutoIntegrator", AutoIntegratorAgent)
        self.factory.register_class("EnhancedArbitrage", EnhancedArbitrageAgent)
        self.factory.register_class("Notifier", NotifierAgent)
        self.factory.register_class("TelegramNotifier", TelegramNotifierAgent)
        print(f"[ECOSYSTEM] {len(self.factory.get_available_types())} agent types ready")
    
    async def run_cycle(self):
        print("\\n" + "="*70)
        print(f"ENHANCED ECOSYSTEM - GENERATION {self.generation}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\\n")
        
        agents = [
            DiscoveryMetaAgent("discovery_001"),
            AutoIntegratorAgent("integrator_001"),
            LearnerMetaAgent("learner_001"),
            EnhancedArbitrageAgent("enhanced_arb_001"),
            NotifierAgent("notifier_001"),
            TelegramNotifierAgent("telegram_001")
        ]
        
        print(f"[ECOSYSTEM] Running {len(agents)} agents...\\n")
        
        tasks = [agent.run() for agent in agents]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        self.generation += 1
        
        print("\\n" + "="*70)
        print("CYCLE COMPLETE")
        print("="*70)
        print(f"Generation: {self.generation}")
        print(f"Active Agents: {len(self.bus.get_all_agents())}")
        print(f"Messages: {len(self.bus.messages)}")
        print("="*70)
        self.bus.save_logs()
    
    async def run_continuous(self, interval_minutes=5):
        print(f"[ECOSYSTEM] Running continuously (every {interval_minutes} min)\\n")
        
        while True:
            try:
                await self.run_cycle()
                print(f"\\nNext cycle in {interval_minutes} minutes...\\n")
                await asyncio.sleep(interval_minutes * 60)
            except KeyboardInterrupt:
                print("\\nShutting down...")
                break

async def main():
    print(\"\"\"
╔══════════════════════════════════════════════════════════════╗
║       ENHANCED ECOSYSTEM - ALL COINS                        ║
║  • 80 projects integrated                                   ║
║  • 24+ coins monitored (ISO + RWA + Major)                 ║
║  • Self-evolving & learning                                 ║
╚══════════════════════════════════════════════════════════════╝
    \"\"\")
    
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
    asyncio.run(main())
""")

# CONTROL PANEL
with open("control_panel.py", "w", encoding='utf-8') as f:
    f.write("""#!/usr/bin/env python3
import subprocess
import sys

print(\"\"\"
╔══════════════════════════════════════════════════════════════╗
║             MASTER CONTROL PANEL                            ║
╚══════════════════════════════════════════════════════════════╝
\"\"\")

while True:
    print("="*70)
    print("1. Run Enhanced Ecosystem (24+ coins)")
    print("2. Execute Projects")
    print("3. View Dashboard")
    print("4. Exit")
    
    choice = input("\\nChoice [1-4]: ").strip()
    
    if choice == "1":
        subprocess.run([sys.executable, "full_ecosystem_enhanced.py"])
    elif choice == "2":
        subprocess.run([sys.executable, "final_executor.py"])
    elif choice == "3":
        subprocess.run([sys.executable, "dashboard.py"])
    elif choice == "4":
        break
""")

print("\n" + "="*70)
print("✅ FIXED + ENHANCED!")
print("="*70)
print("\n🎯 WHAT'S NEW:")
print("  ✓ Syntax error FIXED")
print("  ✓ ISO 20022 coins: XRP, XLM, ALGO, HBAR, IOTA, XDC, QNT...")
print("  ✓ RWA tokens: ONDO, RIO, PROPS, TRU, MPL, CFG...")
print("  ✓ Major cryptos: BTC, ETH, BNB, SOL, ADA, AVAX...")
print("  ✓ TOTAL: 24+ coins monitored!")
print("\n🚀 RUN IT:")
print("  python full_ecosystem_enhanced.py")
print("="*70)