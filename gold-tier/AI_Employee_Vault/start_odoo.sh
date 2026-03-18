#!/bin/bash
# Start Odoo Docker Containers
# Run this after computer restart to start Odoo

echo "============================================================"
echo "🚀 Starting Odoo Docker Containers"
echo "============================================================"

# Check if Docker is running
if ! docker ps > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Create config directory if it doesn't exist
CONFIG_DIR=~/odoo-config
if [ ! -d "$CONFIG_DIR" ]; then
    echo "📁 Creating config directory..."
    mkdir -p "$CONFIG_DIR"
    cat > "$CONFIG_DIR/odoo.conf" << 'EOF'
[options]
addons_path = /mnt/extra-addons
data_dir = /var/lib/odoo
db_host = odoo-db
db_port = 5432
db_user = odoo
db_password = odoo
db_name = odoo_prod
admin_passwd = admin
list_db = true
xmlrpc_port = 8069
EOF
    echo "✅ Config file created"
fi

# Create network if it doesn't exist
if ! docker network ls | grep -q odoo-network; then
    echo "🌐 Creating odoo-network..."
    docker network create odoo-network
fi

# Start database
echo "🐘 Starting PostgreSQL database..."
if docker ps -a --format '{{.Names}}' | grep -q odoo-db; then
    docker start odoo-db
else
    docker run -d --name odoo-db \
        --network odoo-network \
        -e POSTGRES_DB=postgres \
        -e POSTGRES_USER=odoo \
        -e POSTGRES_PASSWORD=odoo \
        -v odoo-data:/var/lib/postgresql/data \
        postgres:15
fi

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 5

# Start Odoo
echo "🧾 Starting Odoo..."
if docker ps -a --format '{{.Names}}' | grep -q odoo; then
    docker rm -f odoo > /dev/null 2>&1
fi

docker run -d --name odoo \
    --network odoo-network \
    -p 8069:8069 \
    -v "$CONFIG_DIR":/etc/odoo \
    odoo:17

# Wait for Odoo to start
echo "⏳ Waiting for Odoo to start..."
sleep 20

# Check status
echo ""
echo "============================================================"
echo "📊 Container Status:"
echo "============================================================"
docker ps --filter "name=odoo" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

# Test connection
echo ""
echo "============================================================"
echo "🔌 Testing Connection:"
echo "============================================================"
AUTH_RESPONSE=$(curl -s -X POST http://localhost:8069/web/session/authenticate \
    -H "Content-Type: application/json" \
    -d '{"jsonrpc":"2.0","method":"call","params":{"db":"odoo_prod","login":"admin","password":"admin"},"id":1}')

if echo "$AUTH_RESPONSE" | grep -q '"uid"'; then
    echo "✅ Odoo is running and accessible!"
    echo ""
    echo "🌐 Access Odoo:"
    echo "   URL: http://localhost:8069"
    echo "   Database: odoo_prod"
    echo "   Username: admin"
    echo "   Password: admin"
else
    echo "⚠️  Odoo is starting up. Please wait a moment and refresh."
fi

echo ""
echo "============================================================"
echo "✅ Done!"
echo "============================================================"
