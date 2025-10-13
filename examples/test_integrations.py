#!/usr/bin/env python3
"""Test all integrations."""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from integrations.borg_god_trader import BorgGodTraderAdapter
from integrations.digital_shield import DigitalShieldAdapter
from integrations.nba_foul import NBAFoulAdapter


async def main():
    print("🧪 Testing All Integrations\n")
    print("="*70)
    
    # Test BorgGodTrader
    print("\n1️⃣  Testing BorgGodTrader (Crypto Trading)...")
    trader = BorgGodTraderAdapter(testnet=True)
    await trader.connect()
    analysis = await trader.analyze_opportunity("BTC/USD")
    print(f"   ✅ Signal: {analysis['signal']}")
    print(f"   Confidence: {analysis['confidence']:.0%}")
    
    # Test DigitalShield
    print("\n2️⃣  Testing DigitalShield (Child Safety)...")
    shield = DigitalShieldAdapter()
    await shield.connect()
    result = await shield.analyze_conversation([
        "Hi there!",
        "How are you?"
    ])
    print(f"   ✅ Risk Level: {result['risk_level']}")
    print(f"   Risk Score: {result['risk_score']:.2f}")
    
    # Test NBA-Foul
    print("\n3️⃣  Testing NBA-Foul (Sports Analytics)...")
    nba = NBAFoulAdapter()
    await nba.connect()
    game = await nba.analyze_game("LAL_BOS_20250110")
    print(f"   ✅ Game analyzed: {game['game_id']}")
    print(f"   Anomalies: {game['anomalies_detected']}")
    
    print("\n" + "="*70)
    print("✅ All Integrations Tested Successfully!\n")


if __name__ == "__main__":
    asyncio.run(main())
