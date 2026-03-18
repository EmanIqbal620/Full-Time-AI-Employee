---
type: invoice
client: Test Client
amount: $500
due_date: 2026-04-08
status: draft
odoo_id: PENDING_MCP_SETUP
created: 2026-03-09T15:30:00
---

# Invoice Record

## Details
- **Client:** Test Client
- **Amount:** $500.00
- **Due Date:** 2026-04-08 (30 days)
- **Invoice Number:** INV-2026-002
- **Odoo ID:** PENDING_MCP_SETUP (awaiting configuration)

## Line Items
| Item | Description | Quantity | Unit Price | Amount |
|------|-------------|----------|------------|--------|
| Consulting Services | AI Employee Implementation - Gold Tier | 1 | $500.00 | $500.00 |

**Subtotal:** $500.00
**Tax (0%):** $0.00
**Total:** $500.00

## Status History
| Date | Status | Notes |
|------|--------|-------|
| 2026-03-09 | Created | Invoice generated via skills/odoo-invoice/SKILL.md |
| 2026-03-09 | Draft | Awaiting Odoo MCP configuration |

## Approval Status
| Threshold | Required | Status |
|-----------|----------|--------|
| Amount | $500 | ⚠️ Requires Approval |
| Rule | $500-$1000 needs approval | Pending |

## Payment Tracking
- [ ] Invoice validated/posted in Odoo
- [ ] Sent to client
- [ ] Reminded (if applicable)
- [ ] Paid
- [ ] Logged to Accounting

## Notes
- This is a TEST invoice created per PROMPT 5 requirements
- Odoo MCP server is built but not configured (needs ODOO_URL, ODOO_DB, ODOO_USER, ODOO_PASS)
- Once Odoo credentials are configured, this invoice will be created via MCP
- Invoice amount ($500) requires approval per Company Handbook rules

## Next Steps
1. Configure Odoo MCP credentials in .env file
2. Create invoice in Odoo via MCP
3. Route for approval (amount = $500, threshold met)
4. Send to client after approval

---
*Created by AI Employee - Odoo Invoice Skill*
*Status: DRAFT - Awaiting Odoo MCP Configuration*
