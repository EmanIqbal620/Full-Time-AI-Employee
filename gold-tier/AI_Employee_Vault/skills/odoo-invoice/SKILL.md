# Skill: Odoo Invoice

## Purpose
Process invoices through Odoo Accounting via MCP integration - create, review, send, and track invoices.

## When To Use
When asked to: "create invoice", "send invoice", "check invoice status", "process payment", "odoo accounting", or "invoice client".

## Prerequisites
- Odoo MCP server must be configured
- MCP servers in mcp-servers/ must include odoo-mcp
- User must have Odoo credentials set up

## Steps To Follow
1. Check mcp-servers/ for Odoo MCP configuration
2. Read Accounting/ for any pending invoice requests
3. Gather invoice details: client, amount, items, due date
4. Use Odoo MCP to create/retrieve invoice
5. Validate invoice data matches Business_Goals.md thresholds
6. For invoices >$500, use create-approval before sending
7. Send invoice via Odoo MCP
8. Log action and update dashboard
9. Save invoice record to Accounting/

## Invoice Output Format
Save to Accounting/invoice-YYYY-MM-DD-CLIENT.md:

```markdown
---
type: invoice
client: [Client Name]
amount: $[amount]
due_date: YYYY-MM-DD
status: [draft/sent/paid/overdue]
odoo_id: [invoice_id]
created: YYYY-MM-DDTHH:MM:SS
---

# Invoice Record

## Details
- **Client:** [Client Name]
- **Amount:** $[amount]
- **Due Date:** [Date]
- **Odoo ID:** [invoice_id]

## Line Items
| Item | Description | Amount |
|------|-------------|--------|
| [Item 1] | [description] | $[amount] |
| [Item 2] | [description] | $[amount] |

## Status History
| Date | Status | Notes |
|------|--------|-------|
| YYYY-MM-DD | Created | Invoice generated |
| YYYY-MM-DD | Sent | Sent to client |

## Payment Tracking
- [ ] Sent
- [ ] Reminded (if applicable)
- [ ] Paid
- [ ] Logged to Accounting

---
*Managed via Odoo MCP*
```

## Approval Rules
| Amount | Action |
|--------|--------|
| <$500 | Auto-send |
| $500-$1000 | Create approval request |
| >$1000 | Require explicit approval |

## MCP Integration
Use Odoo MCP tools for:
- `odoo_create_invoice` - Create new invoice
- `odoo_get_invoice` - Retrieve invoice details
- `odoo_send_invoice` - Send invoice to client
- `odoo_register_payment` - Record payment received
- `odoo_list_invoices` - List all invoices

## Rules
- Always check approval thresholds from Business_Goals.md
- Log every invoice action
- Track payment status
- Flag overdue invoices for follow-up
- Update Dashboard.md with invoice status
- Never modify invoice without approval if pending

## Integration with Other Skills
- Call create-approval for high-value invoices
- Call log-action after each step
- Call update-dashboard with new invoice status
- Call ceo-briefing for weekly financial summary

## Example Usage
"Create invoice for Client X, $750 for consulting" → Creates invoice via Odoo MCP, saves to Accounting/, routes through approval if needed
