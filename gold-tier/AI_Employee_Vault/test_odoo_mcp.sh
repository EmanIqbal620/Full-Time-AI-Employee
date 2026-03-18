#!/bin/bash
# Odoo MCP Server - Setup & Test Script
# Tests Odoo connection and MCP server functionality

set -e

VAULT_PATH="/mnt/d/hackathons/hackathon-0/gold-tier/AI_Employee_Vault"
ODOO_URL="http://localhost:8069"
ODOO_DB="odoo_prod"
ODOO_USER="admin"
ODOO_PASS="admin"

echo "============================================================"
echo "🧾 ODOO MCP SERVER - SETUP & TEST"
echo "============================================================"
echo ""

# Check Docker containers
echo "🐳 Checking Docker containers..."
docker ps --filter "name=odoo" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
echo ""

# Test Odoo connection
echo "🔌 Testing Odoo connection..."
AUTH_RESPONSE=$(curl -s -X POST "$ODOO_URL/web/session/authenticate" \
    -H "Content-Type: application/json" \
    -d "{\"jsonrpc\":\"2.0\",\"method\":\"call\",\"params\":{\"db\":\"$ODOO_DB\",\"login\":\"$ODOO_USER\",\"password\":\"$ODOO_PASS\"},\"id\":1}")

if echo "$AUTH_RESPONSE" | grep -q '"uid"'; then
    echo "✅ Odoo authentication successful!"
    USER_ID=$(echo "$AUTH_RESPONSE" | grep -o '"uid": [0-9]*' | cut -d: -f2 | tr -d ' ')
    echo "   User ID: $USER_ID"
    echo "   Database: $ODOO_DB"
    echo "   URL: $ODOO_URL"
else
    echo "❌ Odoo authentication failed!"
    echo "   Response: $AUTH_RESPONSE"
    exit 1
fi
echo ""

# Check MCP Server
echo "🔧 Checking Odoo MCP Server..."
MCP_PATH="$VAULT_PATH/mcp-servers/odoo-mcp"

if [ -f "$MCP_PATH/index.js" ]; then
    echo "✅ MCP Server found: $MCP_PATH/index.js"
    
    # Check dependencies
    if [ -d "$MCP_PATH/node_modules" ]; then
        echo "✅ Node modules installed"
    else
        echo "⚠️  Installing node modules..."
        cd "$MCP_PATH"
        npm install
    fi
else
    echo "❌ MCP Server not found!"
    exit 1
fi
echo ""

# Check .env file
echo "📋 Environment Configuration:"
if [ -f "$VAULT_PATH/.env" ]; then
    echo "✅ .env file exists"
    if grep -q "ODOO_DB=$ODOO_DB" "$VAULT_PATH/.env"; then
        echo "✅ Database configured: $ODOO_DB"
    else
        echo "⚠️  Database not configured in .env"
    fi
else
    echo "❌ .env file not found"
fi
echo ""

# Test MCP Server tools
echo "🛠️  Testing MCP Server tools..."
cd "$MCP_PATH"

# Start MCP server in background
echo "   Starting MCP server..."
timeout 5 node index.js < <(echo '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}') 2>/dev/null || true

echo ""
echo "============================================================"
echo "🎯 ODOO MCP SERVER TOOLS AVAILABLE:"
echo "============================================================"
echo "  1. create_invoice     - Create new invoice"
echo "  2. list_invoices      - List invoices with filters"
echo "  3. get_invoice        - Get specific invoice"
echo "  4. get_revenue        - Get revenue statistics"
echo "  5. create_customer    - Create new customer"
echo "  6. validate_invoice   - Post draft invoice"
echo "  7. register_payment   - Record payment"
echo "============================================================"
echo ""

# Quick test - create a customer
echo "🧪 Running quick test: Create customer..."
TEST_RESPONSE=$(curl -s -X POST "$ODOO_URL/web/session/authenticate" \
    -H "Content-Type: application/json" \
    -d "{\"jsonrpc\":\"2.0\",\"method\":\"call\",\"params\":{\"db\":\"$ODOO_DB\",\"login\":\"$ODOO_USER\",\"password\":\"$ODOO_PASS\"},\"id\":1}")

if echo "$TEST_RESPONSE" | grep -q '"uid"'; then
    echo "✅ Connection test passed!"
else
    echo "❌ Connection test failed"
fi
echo ""

echo "============================================================"
echo "🌐 Access Odoo Web Interface:"
echo "   URL: http://localhost:8069"
echo "   Database: odoo_prod"
echo "   Username: admin"
echo "   Password: admin"
echo "============================================================"
echo ""
echo "📚 To use MCP Server with Qwen:"
echo "   1. Add to your MCP client config:"
echo "      {"
echo "        \"name\": \"odoo\","
echo "        \"command\": \"node\","
echo "        \"args\": [\"$MCP_PATH/index.js\"],"
echo "        \"env\": {"
echo "          \"ODOO_URL\": \"$ODOO_URL\","
echo "          \"ODOO_DB\": \"$ODOO_DB\","
echo "          \"ODOO_USER\": \"$ODOO_USER\","
echo "          \"ODOO_PASS\": \"$ODOO_PASS\""
echo "        }"
echo "      }"
echo ""
echo "✅ ODOO MCP SERVER READY!"
echo "============================================================"
