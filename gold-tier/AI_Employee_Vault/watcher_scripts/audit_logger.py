#!/usr/bin/env python3
"""
Audit Logger

Reads activity_log.md and converts to JSON audit format for compliance and reporting.
Saves to Logs/audit/DATE_audit.json
"""

import os
import json
import re
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
LOGS_PATH = VAULT_PATH / "Logs"
AUDIT_PATH = LOGS_PATH / "audit"
ACTIVITY_LOG_PATH = LOGS_PATH / "activity_log.md"


def parse_activity_log() -> List[Dict[str, Any]]:
    """Parse activity_log.md and extract entries"""
    entries = []
    
    if not ACTIVITY_LOG_PATH.exists():
        return entries
    
    content = ACTIVITY_LOG_PATH.read_text()
    lines = content.strip().split('\n')
    
    for line in lines:
        # Skip header lines and empty lines
        if not line.strip() or 'TIMESTAMP' in line or 'Format' in line or 'Entries' in line:
            continue
        
        # Parse log entry format: [TIMESTAMP] | [ACTION_TYPE] | [filename] | [details]
        if '|' in line:
            parts = [p.strip() for p in line.split('|')]
            
            if len(parts) >= 4:
                entry = {
                    "timestamp": parts[0].strip(),
                    "action_type": parts[1].strip(),
                    "filename": parts[2].strip(),
                    "details": parts[3].strip() if len(parts) > 3 else "",
                    "parsed_at": datetime.now().isoformat()
                }
                entries.append(entry)
    
    return entries


def categorize_entries(entries: List[Dict]) -> Dict[str, List[Dict]]:
    """Categorize entries by action type"""
    categories = {}
    
    for entry in entries:
        action_type = entry.get("action_type", "UNKNOWN")
        
        if action_type not in categories:
            categories[action_type] = []
        
        categories[action_type].append(entry)
    
    return categories


def generate_statistics(entries: List[Dict]) -> Dict[str, Any]:
    """Generate statistics from entries"""
    stats = {
        "total_entries": len(entries),
        "by_action_type": {},
        "by_date": {},
        "by_hour": {},
        "unique_files": set()
    }
    
    for entry in entries:
        # Count by action type
        action_type = entry.get("action_type", "UNKNOWN")
        stats["by_action_type"][action_type] = stats["by_action_type"].get(action_type, 0) + 1
        
        # Count by date
        timestamp = entry.get("timestamp", "")
        if timestamp:
            try:
                # Parse timestamp (format: YYYY-MM-DDTHH:MM:SS)
                dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                date_str = dt.strftime("%Y-%m-%d")
                hour_str = dt.strftime("%Y-%m-%d %H:00")
                
                stats["by_date"][date_str] = stats["by_date"].get(date_str, 0) + 1
                stats["by_hour"][hour_str] = stats["by_hour"].get(hour_str, 0) + 1
            except (ValueError, AttributeError):
                pass
        
        # Track unique files
        filename = entry.get("filename", "")
        if filename:
            stats["unique_files"].add(filename)
    
    # Convert set to list for JSON serialization
    stats["unique_files"] = list(stats["unique_files"])
    stats["unique_files_count"] = len(stats["unique_files"])
    
    return stats


def detect_anomalies(entries: List[Dict]) -> List[Dict]:
    """Detect potential anomalies in activity"""
    anomalies = []
    
    # Check for high frequency of certain actions
    action_counts = {}
    for entry in entries:
        action_type = entry.get("action_type", "UNKNOWN")
        action_counts[action_type] = action_counts.get(action_type, 0) + 1
    
    # Flag if any action type has unusually high count (> 50)
    for action_type, count in action_counts.items():
        if count > 50:
            anomalies.append({
                "type": "HIGH_FREQUENCY",
                "action_type": action_type,
                "count": count,
                "severity": "medium",
                "description": f"High frequency of {action_type} actions ({count} occurrences)"
            })
    
    # Check for errors
    error_entries = [e for e in entries if "ERROR" in e.get("action_type", "").upper()]
    if error_entries:
        anomalies.append({
            "type": "ERRORS_DETECTED",
            "count": len(error_entries),
            "severity": "high",
            "description": f"{len(error_entries)} error entries detected",
            "entries": error_entries[:5]  # Include first 5 errors
        })
    
    return anomalies


def generate_audit_report(entries: List[Dict]) -> Dict[str, Any]:
    """Generate complete audit report"""
    categories = categorize_entries(entries)
    statistics = generate_statistics(entries)
    anomalies = detect_anomalies(entries)
    
    report = {
        "audit_metadata": {
            "generated_at": datetime.now().isoformat(),
            "source_file": str(ACTIVITY_LOG_PATH),
            "date_range": {
                "start": entries[0]["timestamp"] if entries else None,
                "end": entries[-1]["timestamp"] if entries else None
            }
        },
        "summary": {
            "total_actions": statistics["total_entries"],
            "unique_files_affected": statistics["unique_files_count"],
            "action_types_count": len(statistics["by_action_type"]),
            "anomalies_detected": len(anomalies)
        },
        "statistics": {
            "by_action_type": statistics["by_action_type"],
            "by_date": statistics["by_date"],
            "unique_files": statistics["unique_files"]
        },
        "entries_by_category": categories,
        "all_entries": entries,
        "anomalies": anomalies,
        "compliance": {
            "all_actions_logged": True,
            "audit_trail_complete": len(entries) > 0,
            "issues": [a["description"] for a in anomalies] if anomalies else []
        }
    }
    
    return report


def save_audit_report(report: Dict[str, Any]) -> Path:
    """Save audit report to JSON file"""
    # Ensure audit directory exists
    AUDIT_PATH.mkdir(parents=True, exist_ok=True)
    
    # Generate filename with date
    today = datetime.now().strftime("%Y%m%d")
    filename = f"{today}_audit.json"
    filepath = AUDIT_PATH / filename
    
    # Write JSON with indentation
    with open(filepath, 'w') as f:
        json.dump(report, f, indent=2, default=str)
    
    return filepath


def main():
    """Main entry point"""
    print("=" * 60)
    print("🔍 AUDIT LOGGER")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print(f"Source: {ACTIVITY_LOG_PATH}")
    print("=" * 60)
    
    # Parse activity log
    print("\n📄 Parsing activity_log.md...")
    entries = parse_activity_log()
    print(f"   Found {len(entries)} entries")
    
    if not entries:
        print("⚠️  No entries found in activity log")
        print("   Ensure actions are being logged properly")
        return
    
    # Generate report
    print("\n📊 Generating audit report...")
    report = generate_audit_report(entries)
    
    # Save report
    print("\n💾 Saving audit report...")
    filepath = save_audit_report(report)
    
    # Print summary
    print("\n" + "=" * 60)
    print("✅ AUDIT COMPLETE")
    print("=" * 60)
    print(f"Total Actions: {report['summary']['total_actions']}")
    print(f"Unique Files: {report['summary']['unique_files_affected']}")
    print(f"Action Types: {report['summary']['action_types_count']}")
    print(f"Anomalies: {report['summary']['anomalies_detected']}")
    print(f"\nSaved to: {filepath}")
    print("=" * 60)
    
    # Log the action
    log_entry = f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} | AUDIT_GENERATED | {filepath.name} | Audit report generated\n"
    with open(ACTIVITY_LOG_PATH, "a") as f:
        f.write(log_entry)
    
    return filepath


if __name__ == "__main__":
    main()
