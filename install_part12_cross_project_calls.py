#!/usr/bin/env python3

print("Installing Part 12: Cross-Project Communication...")

# EXAMPLE: Arbitrage agent calls KryptoMoster for predictions
example_code = '''import ccxt
import asyncio
import sys
sys.path.append('core/agents')
from universal_agent import UniversalAgent

class SmartArbitrageAgent(UniversalAgent):
    """Arbitrage that calls KryptoMoster for ML predictions"""
    
    def __init__(self, agent_id):
        super().__init__(agent_id, "SmartArbitrage")
        self.exchanges = {
            'kraken': ccxt.kraken({
                'apiKey': self.get_env('KRAKEN_API_KEY'),
                'secret': self.get_env('KRAKEN_SECRET')
            })
        }
    
    async def run(self):
        await self.broadcast("Smart Arbitrage with ML predictions...", "start")
        
        # Step 1: Get price predictions from KryptoMoster
        print(f"[{self.type}] 🧠 Requesting predictions from KryptoMoster...")
        await self.send_to_type("ExecutableCaller", {
            "execute_project": "kryptomoster",
            "method": "predict",
            "symbols": ["BTC/USDT", "ETH/USDT"]
        }, "request")
        
        # Step 2: Get security audit from Digital Shield
        print(f"[{self.type}] 🛡️ Requesting security audit from Digital Shield...")
        await self.send_to_type("ExecutableCaller", {
            "execute_project": "digital_shield",
            "method": "audit_strategy"
        }, "request")
        
        # Step 3: Do our arbitrage
        opportunities = await self.find_opportunities()
        
        # Step 4: If we find good opportunities, get market sentiment
        if opportunities:
            print(f"[{self.type}] 📊 Getting market sentiment...")
            await self.send_to_type("ExecutableCaller", {
                "execute_project": "market_mood",
                "method": "analyze_sentiment"
            }, "request")
        
        return opportunities
    
    async def find_opportunities(self):
        # Your existing arbitrage logic
        return []

# This shows how ANY agent can call ANY of your 80 projects!
'''

with open("examples/smart_arbitrage_with_ml.py", "w", encoding='utf-8') as f:
    f.write(example_code)

import os
os.makedirs("examples", exist_ok=True)

print("✓ Part 12 complete!")
print("\n" + "="*70)
print("CROSS-PROJECT CALLING ENABLED!")
print("="*70)
print("\nNow ANY agent can call ANY project:")
print("  • Arbitrage → KryptoMoster (get predictions)")
print("  • Trading → Digital Shield (security audit)")
print("  • Any agent → Any of your 80 projects!")
print("="*70)