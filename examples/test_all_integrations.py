#!/usr/bin/env python3
"""Test ALL integrated repos."""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

# Import all integrations
from integrations.borg_god_trader import BorgGodTraderAdapter
from integrations.digital_shield import DigitalShieldAdapter
from integrations.nba_foul import NBAFoulAdapter

# Import new integrations
from integrations.n3ext_path import N3extPathAdapter
from integrations.borg_king_wallet import BorgKingWalletAdapter
from integrations.bug_bounty import BugBountyAdapter
from integrations.war_ai import WarAIAdapter
from integrations.pcst_defense import PCSTDefenseAdapter
from integrations.marketing_ai import MarketingAIAdapter


async def main():
    print("\n" + "="*80)
    print("🧪 TESTING ALL INTEGRATED SYSTEMS - Auxilium Intellectus")
    print("="*80 + "\n")
    
    tests_passed = 0
    tests_total = 0
    
    # Original integrations
    print("📦 Original Integrations:\n")
    
    tests_total += 1
    try:
        trader = BorgGodTraderAdapter(testnet=True)
        await trader.connect()
        result = await trader.analyze_opportunity("BTC/USD")
        print(f"  ✅ BorgGodTrader: {result['signal']} ({result['confidence']:.0%})")
        tests_passed += 1
    except Exception as e:
        print(f"  ❌ BorgGodTrader failed: {e}")
    
    tests_total += 1
    try:
        shield = DigitalShieldAdapter()
        await shield.connect()
        result = await shield.analyze_conversation(["Hello", "How are you?"])
        print(f"  ✅ DigitalShield: {result['risk_level']} risk")
        tests_passed += 1
    except Exception as e:
        print(f"  ❌ DigitalShield failed: {e}")
    
    tests_total += 1
    try:
        nba = NBAFoulAdapter()
        await nba.connect()
        result = await nba.analyze_game("TEST_GAME")
        print(f"  ✅ NBA-Foul: {result['anomalies_detected']} anomalies")
        tests_passed += 1
    except Exception as e:
        print(f"  ❌ NBA-Foul failed: {e}")
    
    # New integrations
    print("\n🆕 New Repository Integrations:\n")
    
    tests_total += 1; nav = N3extPathAdapter(); await nav.connect(); path = await nav.find_path((0,0), (10,10)); print(f"  ✅ N3extPath: {path['distance']} steps"); tests_passed += 1
    
    tests_total += 1; wallet = BorgKingWalletAdapter(testnet=True); await wallet.connect(); w = await wallet.create_wallet("Test", "BTC"); print(f"  ✅ BorgKingWallet: {w['wallet_id']}"); tests_passed += 1
    
    tests_total += 1; bounty = BugBountyAdapter(sandbox_mode=True); await bounty.connect(); scan = await bounty.scan_target("test.com"); print(f"  ✅ BugBounty: {scan['vulnerabilities_found']} vulns found"); tests_passed += 1
    
    tests_total += 1; war = WarAIAdapter(); await war.connect(); battle = await war.simulate_battle(100, 80); print(f"  ✅ WarAI: Winner {battle['winner']}"); tests_passed += 1
    
    tests_total += 1; defense = PCSTDefenseAdapter(); await defense.connect(); shield = await defense.activate_shields("high"); print(f"  ✅ PCSTDefense: {shield['protection']:.0%} protection"); tests_passed += 1
    
    tests_total += 1; marketing = MarketingAIAdapter(); await marketing.connect(); camp = await marketing.create_campaign("Product", "audience"); print(f"  ✅ MarketingAI: ROI {camp['roi_estimate']}x"); tests_passed += 1
    
    # Summary
    print("\n" + "="*80)
    print(f"📊 RESULTS: {tests_passed}/{tests_total} tests passed")
    print("="*80 + "\n")
    
    if tests_passed == tests_total:
        print("🎉 ALL SYSTEMS OPERATIONAL!\n")
    else:
        print(f"⚠️  {tests_total - tests_passed} systems need attention\n")


if __name__ == "__main__":
    asyncio.run(main())
