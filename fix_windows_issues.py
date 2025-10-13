#!/usr/bin/env python3
"""
Fix Windows Console Issues - SwarmAI Ecosystem
Fixes emoji encoding errors and datetime warnings.
"""

import os
import re
from pathlib import Path

def fix_file(filepath):
    """Fix emojis and datetime in a Python file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    changes = []
    
    # Fix datetime.now(timezone.utc) deprecation
    if 'datetime.now(timezone.utc)' in content:
        content = content.replace(
            'datetime.now(timezone.utc)',
            'datetime.now(timezone.utc)'
        )
        changes.append("Fixed datetime.now(timezone.utc) deprecation")
    
    # Fix emoji logging - replace emojis with ASCII
    emoji_map = {
        '[START]': '[START]',
        '[TARGET]': '[TARGET]',
        '[OK]': '[OK]',
        '[ERROR]': '[ERROR]',
        '[WARN]': '[WARN]',
        '[STATS]': '[STATS]',
        '[SEARCH]': '[SEARCH]',
        '[PACKAGE]': '[PACKAGE]',
        '[LINK]': '[LINK]',
        '[SECURE]': '[SECURE]',
        '[SHIELD]': '[SHIELD]',
        '[SAVE]': '[SAVE]',
        '[FIRE]': '[FIRE]',
        '[TIME]': '[TIME]',
        '[NOTE]': '[NOTE]',
        '[WEB]': '[WEB]',
        '[SUCCESS]': '[SUCCESS]',
        '[IDEA]': '[IDEA]',
        '[TOOL]': '[TOOL]',
        '[DOC]': '[DOC]',
        '[TEST]': '[TEST]',
        '[ALERT]': '[ALERT]',
        '[SIGNAL]': '[SIGNAL]',
        '[UPDATE]': '[UPDATE]',
        '[FAST]': '[FAST]',
        '[GAME]': '[GAME]',
        '[WIN]': '[WIN]',
        '[MONEY]': '[MONEY]',
        '[LOCK]': '[LOCK]',
        '[GROWTH]': '[GROWTH]',
        '[BOT]': '[BOT]',
        '[BRAIN]': '[BRAIN]',
        '[CODE]': '[CODE]',
        '[BUG]': '[BUG]',
        '[BUILD]': '[BUILD]',
        '[MOBILE]': '[MOBILE]',
        '[NOTIFY]': '[NOTIFY]',
        '[ART]': '[ART]',
        '[BOOK]': '[BOOK]',
        '[STAR]': '[STAR]',
        '[CONFIG]': '[CONFIG]',
        '[GIFT]': '[GIFT]',
        '[KEY]': '[KEY]',
        '[FILE]': '[FILE]',
        '[SEND]': '[SEND]',
        '[RECEIVE]': '[RECEIVE]',
        '[ACTION]': '[ACTION]',
        '[MIC]': '[MIC]',
        '[VIDEO]': '[VIDEO]',
        '[IMAGE]': '[IMAGE]',
        '[SOUND]': '[SOUND]',
        '[MUTE]': '[MUTE]',
        '[CALL]': '[CALL]',
        '[CHAT]': '[CHAT]',
        '[POST]': '[POST]',
        '[EMPTY]': '[EMPTY]',
        '[INBOX]': '[INBOX]',
        '[MESSAGE]': '[MESSAGE]',
        '[EMAIL]': '[EMAIL]',
        '[TAG]': '[TAG]',
        '[BOOKMARK]': '[BOOKMARK]',
        '[PIN]': '[PIN]',
        '[LOCATION]': '[LOCATION]',
        '[MAP]': '[MAP]',
        '[COMPASS]': '[COMPASS]',
        '[TIMER]': '[TIMER]',
        '[CLOCK]': '[CLOCK]',
        '[HOURGLASS]': '[HOURGLASS]',
        '[1OCLOCK]': '[1OCLOCK]',
        '[2OCLOCK]': '[2OCLOCK]',
    }
    
    for emoji, ascii_replacement in emoji_map.items():
        if emoji in content:
            content = content.replace(emoji, ascii_replacement)
            changes.append(f"Replaced {emoji} with {ascii_replacement}")
    
    # Only write if changes were made
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        return True, changes
    
    return False, []

def main():
    """Fix all Python files in the ecosystem."""
    print("[TOOL] Fixing Windows Console Issues...")
    print("="*70)
    
    base_path = Path(".")
    python_files = list(base_path.rglob("*.py"))
    
    fixed_count = 0
    total_changes = 0
    
    for py_file in python_files:
        # Skip venv and temp directories
        if 'venv' in str(py_file) or 'temp_' in str(py_file) or '__pycache__' in str(py_file):
            continue
        
        try:
            was_fixed, changes = fix_file(py_file)
            if was_fixed:
                fixed_count += 1
                total_changes += len(changes)
                print(f"\n  ✓ Fixed: {py_file}")
                for change in changes[:3]:  # Show first 3 changes
                    print(f"    - {change}")
                if len(changes) > 3:
                    print(f"    ... and {len(changes) - 3} more")
        except Exception as e:
            print(f"\n  ✗ Error fixing {py_file}: {e}")
    
    print("\n" + "="*70)
    print("[OK] FIXES COMPLETE!")
    print("="*70)
    print(f"\nFixed {fixed_count} files with {total_changes} total changes")
    print("\n[TARGET] Now try running again:")
    print("  python -m core.swarm_director --consent --mode dryrun")

if __name__ == "__main__":
    main()
