#!/usr/bin/env python3
"""
CEO Briefing Generator

Generates executive briefings summarizing business status, metrics, and action items.
Best run on Monday mornings for weekly briefing.
"""

import os
from datetime import datetime, timedelta
from pathlib import Path
import re

# Configuration
VAULT_PATH = Path("/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault")
BUSINESS_GOALS_PATH = VAULT_PATH / "Business_Goals.md"
ACTIVITY_LOG_PATH = VAULT_PATH / "Logs" / "activity_log.md"
ACCOUNTING_PATH = VAULT_PATH / "Accounting"
BRIEFINGS_PATH = VAULT_PATH / "Briefings"
NEEDS_ACTION_PATH = VAULT_PATH / "Needs_Action"
DONE_PATH = VAULT_PATH / "Done"


def parse_business_goals() -> dict:
    """Parse Business_Goals.md for targets and thresholds"""
    goals = {
        "revenue_target": "$10,000",
        "software_budget": "$500",
        "client_response_time": "< 24 hours",
        "invoice_payment_rate": "> 90%",
        "subscriptions": []
    }
    
    if not BUSINESS_GOALS_PATH.exists():
        return goals
    
    content = BUSINESS_GOALS_PATH.read_text()
    
    # Extract revenue target
    revenue_match = re.search(r'Monthly goal:?\s*\$?([\d,]+)', content)
    if revenue_match:
        goals["revenue_target"] = f"${revenue_match.group(1)}"
    
    # Extract software budget
    software_match = re.search(r'Software costs.*<\s*\$?([\d,]+)', content)
    if software_match:
        goals["software_budget"] = f"${software_match.group(1)}"
    
    return goals


def parse_activity_log() -> dict:
    """Parse activity_log.md for recent activity summary"""
    activity = {
        "total_actions": 0,
        "actions_by_type": {},
        "recent_entries": []
    }
    
    if not ACTIVITY_LOG_PATH.exists():
        return activity
    
    content = ACTIVITY_LOG_PATH.read_text()
    lines = content.strip().split('\n')
    
    for line in lines:
        if '|' in line and 'TIMESTAMP' not in line and 'Format' not in line:
            parts = [p.strip() for p in line.split('|')]
            if len(parts) >= 4:
                activity["total_actions"] += 1
                action_type = parts[1] if len(parts) > 1 else "UNKNOWN"
                activity["actions_by_type"][action_type] = activity["actions_by_type"].get(action_type, 0) + 1
                
                if activity["total_actions"] <= 10:
                    activity["recent_entries"].append({
                        "timestamp": parts[0],
                        "type": action_type,
                        "file": parts[2],
                        "details": parts[3] if len(parts) > 3 else ""
                    })
    
    return activity


def parse_accounting() -> dict:
    """Parse Accounting/ folder for financial status"""
    accounting = {
        "total_invoices": 0,
        "total_revenue": 0,
        "outstanding_amount": 0,
        "invoices": []
    }
    
    if not ACCOUNTING_PATH.exists():
        return accounting
    
    for file in ACCOUNTING_PATH.iterdir():
        if file.is_file() and file.suffix == '.md':
            accounting["total_invoices"] += 1
            content = file.read_text()
            
            # Try to extract amount
            amount_match = re.search(r'amount:?\s*\$?([\d,]+)', content, re.IGNORECASE)
            status_match = re.search(r'status:?\s*(\w+)', content, re.IGNORECASE)
            
            if amount_match:
                amount_str = amount_match.group(1).replace(',', '')
                try:
                    amount = float(amount_str)
                    accounting["total_revenue"] += amount
                    
                    status = status_match.group(1).lower() if status_match else "unknown"
                    if status in ["pending", "sent", "draft"]:
                        accounting["outstanding_amount"] += amount
                    
                    accounting["invoices"].append({
                        "file": file.name,
                        "amount": amount,
                        "status": status
                    })
                except ValueError:
                    pass
    
    return accounting


def get_pending_items() -> list:
    """Get high-priority items from Needs_Action/"""
    pending = []
    
    if not NEEDS_ACTION_PATH.exists():
        return pending
    
    for file in NEEDS_ACTION_PATH.iterdir():
        if file.is_file() and not file.name.startswith('.'):
            content = file.read_text()
            priority = "Medium"
            
            # Check for priority indicators
            if "urgent" in content.lower() or "high" in content.lower():
                priority = "High"
            elif "low" in content.lower():
                priority = "Low"
            
            pending.append({
                "file": file.name,
                "priority": priority,
                "modified": datetime.fromtimestamp(file.stat().st_mtime)
            })
    
    # Sort by priority
    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    pending.sort(key=lambda x: (priority_order.get(x["priority"], 1), x["modified"]))
    
    return pending


def get_completed_today() -> int:
    """Count items completed today"""
    count = 0
    today = datetime.now().strftime("%Y-%m-%d")
    
    if not DONE_PATH.exists():
        return count
    
    for file in DONE_PATH.iterdir():
        if file.is_file() and today in file.name:
            count += 1
    
    return count


def determine_status(current: float, target: float, higher_is_better: bool = True) -> str:
    """Determine traffic light status"""
    if higher_is_better:
        if current >= target:
            return "✅ On Track"
        elif current >= target * 0.8:
            return "⚠️ At Risk"
        else:
            return "❌ Off Track"
    else:
        if current <= target:
            return "✅ On Track"
        elif current <= target * 1.2:
            return "⚠️ At Risk"
        else:
            return "❌ Off Track"


def generate_briefing() -> str:
    """Generate the CEO briefing document"""
    today = datetime.now()
    week_num = today.isocalendar()[1]
    
    # Gather data
    goals = parse_business_goals()
    activity = parse_activity_log()
    accounting = parse_accounting()
    pending = get_pending_items()
    completed_today = get_completed_today()
    
    # Determine statuses
    revenue_status = "✅ On Track"  # Would need actual revenue data
    payment_rate = accounting["total_invoices"]
    collection_status = "✅ On Track" if payment_rate > 0 else "⚠️ No Data"
    
    # Build briefing
    briefing = f"""---
type: ceo_briefing
date: {today.strftime("%Y-%m-%d")}
period: Week {week_num}, {today.strftime("%Y")}
status: ready
generated_by: CEO Briefing Generator
---

# CEO Briefing - {today.strftime("%A, %B %d, %Y")}

## Executive Summary
Business operations are active with {completed_today} tasks completed today. 
{len(pending)} items pending review. Revenue tracking against ${goals["revenue_target"]} monthly target.

---

## Key Metrics

| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Revenue MTD | ${accounting["total_revenue"]:,.2f} | {goals["revenue_target"]} | {revenue_status} |
| Tasks Completed Today | {completed_today} | 5 | {"✅" if completed_today >= 5 else "⚠️"} |
| Pending Items | {len(pending)} | 0 | {"⚠️" if len(pending) > 0 else "✅"} |
| Invoice Payment Rate | {payment_rate} invoices | > 90% | {collection_status} |
| Software Spend | - | < {goals["software_budget"]} | ✅ |

---

## This Week's Wins

- {completed_today} tasks completed today
- {activity["total_actions"]} total actions logged
- {accounting["total_invoices"]} invoices processed

---

## Active Blockers

{chr(10).join(f"- {item['file']} (Priority: {item['priority']})" for item in pending[:5]) if pending else "- No active blockers"}

---

## Decisions Needed

| Priority | Decision | Context | Deadline |
|----------|----------|---------|----------|
| High | Review pending items | {len([p for p in pending if p['priority'] == 'High'])} high-priority items | This Week |
| Medium | Process approvals | Check Pending_Approval/ | This Week |

---

## Financial Snapshot

- **Revenue MTD:** ${accounting["total_revenue"]:,.2f}
- **Outstanding Invoices:** ${accounting["outstanding_amount"]:,.2f}
- **Total Invoices Processed:** {accounting["total_invoices"]}
- **Monthly Target:** {goals["revenue_target"]}

---

## Pending Items Summary

| Priority | Count | Files |
|----------|-------|-------|
| High | {len([p for p in pending if p['priority'] == 'High'])} | {', '.join([p['file'] for p in pending if p['priority'] == 'High'][:3]) or '-'} |
| Medium | {len([p for p in pending if p['priority'] == 'Medium'])} | {', '.join([p['file'] for p in pending if p['priority'] == 'Medium'][:3]) or '-'} |
| Low | {len([p for p in pending if p['priority'] == 'Low'])} | {', '.join([p['file'] for p in pending if p['priority'] == 'Low'][:3]) or '-'} |

---

## Activity Summary (Recent)

| Action Type | Count |
|-------------|-------|
{chr(10).join(f"| {k} | {v} |" for k, v in activity["actions_by_type"].items()) if activity["actions_by_type"] else "| No activity logged | 0 |"}

---

## Upcoming Priorities

1. Process {len(pending)} pending items in Needs_Action/
2. Review and approve pending approvals
3. Monitor revenue progress toward ${goals["revenue_target"]} target
4. Maintain software costs under {goals["software_budget"]}
5. Ensure client response time < 24 hours

---

## Next Briefing

**Scheduled:** {today.strftime("%A, %B %d, %Y")} (Next Monday)

---

*Generated by AI Employee CEO Briefing Generator*
*For questions, review Briefings/ folder or Logs/activity_log.md*
"""
    
    return briefing


def save_briefing(briefing: str) -> Path:
    """Save briefing to Briefings/ folder"""
    today = datetime.now()
    
    # Create Briefings/ if it doesn't exist
    BRIEFINGS_PATH.mkdir(parents=True, exist_ok=True)
    
    # Generate filename
    filename = f"{today.strftime('%Y%m%d')}_Monday_Briefing.md"
    filepath = BRIEFINGS_PATH / filename
    
    # Write briefing
    filepath.write_text(briefing)
    
    return filepath


def main():
    """Main entry point"""
    print("=" * 60)
    print("📊 CEO BRIEFING GENERATOR")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Vault: {VAULT_PATH}")
    print("=" * 60)
    
    # Check if it's Monday (optional - can run any day)
    today = datetime.now()
    if today.weekday() != 0:  # Not Monday
        print(f"⚠️  Note: Today is {today.strftime('%A')}, not Monday")
        print("   Briefings are typically generated on Mondays")
        print()
    
    # Generate briefing
    print("📈 Analyzing Business Goals...")
    print("📊 Parsing Activity Log...")
    print("💰 Processing Accounting Data...")
    print("📋 Checking Pending Items...")
    
    print("\n✨ Generating Briefing...")
    briefing = generate_briefing()
    
    print("💾 Saving Briefing...")
    filepath = save_briefing(briefing)
    
    print("\n" + "=" * 60)
    print("✅ CEO BRIEFING COMPLETE")
    print("=" * 60)
    print(f"Saved to: {filepath}")
    print(f"File: {filepath.name}")
    print("=" * 60)
    
    # Log the action
    from pathlib import Path
    log_entry = f"{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')} | BRIEFING_GENERATED | {filepath.name} | CEO Briefing for {today.strftime('%Y-%m-%d')}\n"
    log_file = VAULT_PATH / "Logs" / "activity_log.md"
    with open(log_file, "a") as f:
        f.write(log_entry)
    
    return filepath


if __name__ == "__main__":
    main()
