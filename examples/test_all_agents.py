#!/usr/bin/env python3
"""Test all agent types."""
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from agents.researcher import ResearchAgent
from agents.coder import CoderAgent
from agents.red_team import RedTeamAgent
from agents.blue_team import BlueTeamAgent


async def main():
    print("🧪 Testing All Agent Types\n")
    print("="*70)
    
    # Test Researcher
    print("\n1️⃣  Testing Researcher Agent...")
    researcher = ResearchAgent("researcher_001")
    research_result = await researcher.research("AI security best practices")
    print(f"   ✅ {research_result['summary']}")
    print(f"   Confidence: {research_result['confidence']:.0%}")
    
    # Test Coder
    print("\n2️⃣  Testing Coder Agent...")
    coder = CoderAgent("coder_001")
    code_result = await coder.write_code("authentication system", "python")
    print(f"   ✅ Code generated for {code_result['task']}")
    print(f"   Tasks completed: {coder.tasks_completed}")
    
    # Test Red Team
    print("\n3️⃣  Testing Red Team Agent (Sandboxed)...")
    redteam = RedTeamAgent("redteam_001", sandbox_mode=True)
    red_result = await redteam.simulate_attack("test_system", "penetration_test")
    print(f"   ✅ Found {len(red_result['vulnerabilities_found'])} vulnerabilities")
    print(f"   Sandbox: {red_result['sandbox']}")
    
    # Test Blue Team
    print("\n4️⃣  Testing Blue Team Agent...")
    blueteam = BlueTeamAgent("blueteam_001")
    blue_result = await blueteam.monitor_system("production", 1)
    print(f"   ✅ Monitoring complete")
    print(f"   System Health: {blue_result['system_health']}")
    print(f"   Events: {blue_result['events_detected']}")
    
    print("\n" + "="*70)
    print("✅ All Agents Tested Successfully!\n")


if __name__ == "__main__":
    asyncio.run(main())
