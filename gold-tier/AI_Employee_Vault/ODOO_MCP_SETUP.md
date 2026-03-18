# 🧾 Odoo MCP Integration Guide

## ✅ Status: COMPLETE & READY

The Odoo MCP Server is fully integrated and ready to use with your AI Employee Vault.

---

## 📋 What's Ready

| Component | Status | Location |
|-----------|--------|----------|
| **Odoo Docker** | ✅ Running | `odoo:17` on port 8069 |
| **PostgreSQL** | ✅ Running | `postgres:15` container |
| **Odoo MCP Server** | ✅ Built | `mcp-servers/odoo-mcp/` |
| **Database** | ✅ Initialized | `odoo_prod` with base module |
| **Credentials** | ✅ Configured | `.env` file updated |

---

## 🐳 Docker Setup

### Running Containers

```bash
# Check status
docker ps --filter "name=odoo"
```

**Expected output:**
```
CONTAINER ID   IMAGE         COMMAND   STATUS    PORTS                    NAMES
xxx            odoo:17       "..."     Up        0.0.0.0:8069->8069/tcp   odoo
yyy            postgres:15   "..."     Up        5432/tcp                 odoo-db
```

### Docker Network

Both containers are on the `odoo-network` bridge network for internal communication.

### Access Odoo Web Interface

- **URL:** http://localhost:8069
- **Database:** odoo_prod
- **Username:** admin
- **Password:** admin

---

## 🔧 MCP Server Configuration

### Environment Variables (in `.env`)

```bash
ODOO_URL=http://localhost:8069
ODOO_DB=odoo_prod
ODOO_USER=admin
ODOO_PASS=admin
```

### MCP Client Configuration

Add to your MCP client config (e.g., `~/.qwen/mcp.json`):

```json
{
  "mcpServers": {
    "odoo": {
      "command": "node",
      "args": ["/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault/mcp-servers/odoo-mcp/index.js"],
      "env": {
        "ODOO_URL": "http://localhost:8069",
        "ODOO_DB": "odoo_prod",
        "ODOO_USER": "admin",
        "ODOO_PASS": "admin"
      }
    }
  }
}
```

---

## 🛠️ Available Tools

| Tool | Description | Parameters |
|------|-------------|------------|
| `create_invoice` | Create new invoice | `partner_name`, `lines`, `invoice_date`, `due_date` |
| `list_invoices` | List invoices | `state`, `partner_id`, `limit` |
| `get_invoice` | Get invoice details | `invoice_id` or `invoice_name` |
| `get_revenue` | Get revenue stats | `date_from`, `date_to` |
| `create_customer` | Create customer | `name`, `email`, `phone`, `address` |
| `validate_invoice` | Post draft invoice | `invoice_id` |
| `register_payment` | Record payment | `invoice_id`, `amount`, `payment_date` |

---

## 📚 Usage Examples

### Create a Customer

```json
{
  "name": "create_customer",
  "arguments": {
    "name": "Acme Corporation",
    "email": "contact@acme.com",
    "phone": "+1-555-123-4567",
    "city": "New York",
    "country": "United States"
  }
}
```

**Response:**
```
Customer created successfully!
Customer ID: 12
Name: Acme Corporation
```

---

### Create an Invoice

```json
{
  "name": "create_invoice",
  "arguments": {
    "partner_name": "Acme Corporation",
    "invoice_date": "2026-03-14",
    "due_date": "2026-04-14",
    "lines": [
      {
        "name": "Consulting Services",
        "quantity": 10,
        "price_unit": 150
      },
      {
        "name": "Software License",
        "quantity": 1,
        "price_unit": 500
      }
    ]
  }
}
```

**Response:**
```
Invoice created successfully!
Invoice ID: 5
Customer ID: 12
Lines: 2

Use validate_invoice to post this invoice.
```

---

### Validate (Post) an Invoice

```json
{
  "name": "validate_invoice",
  "arguments": {
    "invoice_id": 5
  }
}
```

**Response:**
```
Invoice 5 validated and posted successfully!
```

---

### Register a Payment

```json
{
  "name": "register_payment",
  "arguments": {
    "invoice_id": 5,
    "amount": 2000,
    "payment_date": "2026-03-20",
    "payment_method": "bank_transfer"
  }
}
```

**Response:**
```
Payment registered successfully!
Payment ID: 3
Amount: 2000
Invoice: 5
```

---

### List Invoices

```json
{
  "name": "list_invoices",
  "arguments": {
    "state": "posted",
    "limit": 10
  }
}
```

---

### Get Revenue Statistics

```json
{
  "name": "get_revenue",
  "arguments": {
    "date_from": "2026-01-01",
    "date_to": "2026-03-31"
  }
}
```

**Response:**
```json
{
  "total_revenue": 15000,
  "outstanding": 5000,
  "paid": 10000,
  "invoice_count": 8,
  "collection_rate": "66.67%",
  "period": {
    "from": "2026-01-01",
    "to": "2026-03-31"
  }
}
```

---

## 🧪 Testing

### Run the Test Script

```bash
cd /mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault
bash test_odoo_mcp.sh
```

**Expected output:**
```
============================================================
🧾 ODOO MCP SERVER - SETUP & TEST
============================================================

🐳 Checking Docker containers...
NAMES     STATUS    PORTS
odoo      Up        0.0.0.0:8069->8069/tcp
odoo-db   Up        5432/tcp

🔌 Testing Odoo connection...
✅ Odoo authentication successful!
   User ID: 2
   Database: odoo_prod
   URL: http://localhost:8069

🔧 Checking Odoo MCP Server...
✅ MCP Server found
✅ Node modules installed

🛠️  Testing MCP Server tools...
   Starting MCP server...

============================================================
🎯 ODOO MCP SERVER TOOLS AVAILABLE:
============================================================
  1. create_invoice
  2. list_invoices
  3. get_invoice
  4. get_revenue
  5. create_customer
  6. validate_invoice
  7. register_payment
============================================================

✅ ODOO MCP SERVER READY!
============================================================
```

---

## 📁 File Structure

```
AI_Employee_Vault/
├── mcp-servers/
│   └── odoo-mcp/
│       ├── index.js           # MCP server code
│       ├── package.json       # Node.js dependencies
│       └── node_modules/      # Installed packages
├── docker-compose.yml         # Docker setup
├── .env                       # Environment variables
├── test_odoo_mcp.sh           # Test script
└── Accounting/
    └── TEMPLATE_Transaction.md
```

---

## 🔐 Security Notes

1. **Change default password** after first login in Odoo web interface
2. **Never commit `.env`** to version control (it's in `.gitignore`)
3. **Use API keys** instead of passwords for production
4. **Enable HTTPS** when exposing Odoo externally

---

## 🛠️ Troubleshooting

### "Connection refused"

**Solution:** Check if Docker containers are running:
```bash
docker ps
```

### "Database not found"

**Solution:** Verify database name in `.env`:
```bash
grep ODOO_DB .env
```

### "Authentication failed"

**Solution:** Check credentials:
```bash
# Test manually
curl -X POST http://localhost:8069/web/session/authenticate \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"call","params":{"db":"odoo_prod","login":"admin","password":"admin"},"id":1}'
```

### "Module not loaded"

**Solution:** Install additional Odoo modules:
```bash
docker exec odoo odoo -d odoo_prod -i account --stop-after-init
```

---

## 📚 Next Steps

1. **Install Accounting Module:**
   ```bash
   docker exec odoo odoo -d odoo_prod -i account --stop-after-init
   ```

2. **Configure Company Data:**
   - Open http://localhost:8069
   - Go to Settings → Companies
   - Update your company information

3. **Create Products:**
   - Go to Invoicing → Products → Products
   - Add your service products

4. **Set Up Payment Methods:**
   - Go to Invoicing → Configuration → Payment Methods

---

## 🔗 Useful Links

- **Odoo Documentation:** https://www.odoo.com/documentation/17.0/
- **Odoo API Docs:** https://www.odoo.com/documentation/17.0/developer/reference/backend/orm.html
- **GraphiQL Playground:** http://localhost:8069/web/database/manager

---

<div align="center">

**🎉 Odoo MCP Server Ready!**

*Version: 1.0 | Odoo 17 | Last Updated: 2026-03-14*

</div>
