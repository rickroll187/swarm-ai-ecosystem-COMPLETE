#!/usr/bin/env python3
import json
import os
from datetime import datetime

def load_json(filepath, default=None):
    if os.path.exists(filepath):
        with open(filepath) as f:
            return json.load(f)
    return default or {}

print("="*80)
print(" "*20 + "ECOSYSTEM LIVE DASHBOARD")
print("="*80)

# Load catalog
catalog = load_json("knowledge_base/project_registry/catalog.json")
if catalog:
    total = sum(len(projects) for projects in catalog.values())
    print(f"\n📦 DISCOVERED PROJECTS: {total}")
    print("\nBy Category:")
    for category, projects in sorted(catalog.items()):
        print(f"  • {category}: {len(projects)} projects")
        # Show first 3 projects in each category
        project_names = list(projects.keys())[:3]
        for name in project_names:
            print(f"    - {name}")
        if len(projects) > 3:
            print(f"    ... and {len(projects)-3} more")

# Load messages
messages = load_json("data/message_log.json", [])
if messages:
    print(f"\n💬 TOTAL MESSAGES: {len(messages)}")
    
    # Count by agent type
    agent_types = {}
    for msg in messages:
        sender_type = msg.get('sender_type', 'unknown')
        agent_types[sender_type] = agent_types.get(sender_type, 0) + 1
    
    print("\nMessages by Agent Type:")
    for agent_type, count in sorted(agent_types.items(), key=lambda x: x[1], reverse=True):
        print(f"  • {agent_type}: {count} messages")
    
    print("\n🔴 RECENT ACTIVITY (Last 10):")
    for msg in messages[-10:]:
        time = msg.get('timestamp', '')[:19]
        sender = msg.get('sender_type', 'unknown')
        recipient = msg.get('recipient', 'unknown')
        msg_type = msg.get('type', 'info')
        
        # Format nicely
        emoji = {
            'start': '🚀',
            'alert': '🚨',
            'share_data': '📊',
            'request': '❓',
            'agent_spawned': '✨'
        }.get(msg_type, '📝')
        
        print(f"  {emoji} [{time}] {sender} -> {recipient} ({msg_type})")

# Load learning history
experiences = load_json("knowledge_base/learning_history/experience.json", [])
if experiences:
    successes = sum(1 for e in experiences if e.get('success'))
    success_rate = (successes / len(experiences)) * 100 if experiences else 0
    
    print(f"\n🧠 LEARNING INTELLIGENCE:")
    print(f"  Total Experiences: {len(experiences)}")
    print(f"  Successes: {successes}")
    print(f"  Success Rate: {success_rate:.1f}%")
    
    # Show learning by agent type
    by_type = {}
    for exp in experiences:
        agent_type = exp.get('agent_type', 'unknown')
        if agent_type not in by_type:
            by_type[agent_type] = {'total': 0, 'success': 0}
        by_type[agent_type]['total'] += 1
        if exp.get('success'):
            by_type[agent_type]['success'] += 1
    
    print("\n  Performance by Agent Type:")
    for agent_type, stats in sorted(by_type.items()):
        rate = (stats['success'] / stats['total']) * 100 if stats['total'] > 0 else 0
        print(f"    • {agent_type}: {rate:.0f}% ({stats['success']}/{stats['total']})")

# Active agents info from messages
if messages:
    active_agents = set()
    for msg in messages:
        active_agents.add(msg.get('sender_type', 'unknown'))
    
    print(f"\n🤖 ACTIVE AGENT TYPES: {len(active_agents)}")
    for agent_type in sorted(active_agents):
        print(f"  • {agent_type}")

print("\n" + "="*80)
print("\n🟢 System Status: OPERATIONAL")
print("💰 Arbitrage: MONITORING")
print("🔍 Discovery: ACTIVE ({} projects)".format(total if catalog else 0))
print("📚 Learning: ENABLED ({} experiences)".format(len(experiences)))
print("🤖 Agents: {} types active".format(len(active_agents) if messages else 0))
print("\n" + "="*80)

# Show what you can do
print("\n💡 AVAILABLE COMMANDS:")
print("  python full_ecosystem.py    - Run the ecosystem")
print("  python dashboard.py         - View this dashboard")
print("  python call_project.py      - Call any of the 79 projects")
print("\n" + "="*80)
