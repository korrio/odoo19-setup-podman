#!/bin/bash

# Odoo 19 Setup Script for Thai Business (CRM, Sales, Accounting, Finance, POS)
# =============================================================================

set -e

echo "🚀 Setting up Odoo 19 for Thai Business..."
echo ""

# Check if podman is installed
if ! command -v podman &> /dev/null; then
    echo "❌ Podman is not installed. Please install Podman first."
    exit 1
fi

# Check if podman-compose is installed
if ! command -v podman-compose &> /dev/null; then
    echo "⚠️  podman-compose not found. Installing..."
    pip3 install podman-compose || pip install podman-compose
fi

echo "📦 Pulling required images..."
podman pull docker.io/library/postgres:16-alpine
podman pull docker.io/odoo:19.0

echo ""
echo "🗄️  Starting PostgreSQL database..."
podman-compose up -d db

echo "⏳ Waiting for database to be ready..."
sleep 10

echo ""
echo "🏢 Starting Odoo 19 with Thai localization and Business modules..."
echo "   Modules: CRM, Sales, Accounting, POS, Inventory, Purchase, Project"
podman-compose up -d odoo

echo ""
echo "⏳ Waiting for Odoo to initialize (this may take 2-3 minutes)..."
sleep 30

echo ""
echo "✅ Odoo 19 setup complete!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🌐 Odoo Web Interface: http://localhost:8070"
echo "  🔧 Database: odoo-thai-business"
echo "  👤 Default Login: admin / admin"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📦 Pre-configured Modules:"
echo "   • CRM - Customer Relationship Management"
echo "   • Sales - Sales Orders and Quotations"
echo "   • Accounting - Thai GAAP with VAT & WHT"
echo "   • POS - Point of Sale with Thai Receipt"
echo "   • Inventory - Stock Management"
echo "   • Purchase - Purchase Orders"
echo "   • Project - Project Management"
echo ""
echo "📋 Next Steps:"
echo "   1. Open http://localhost:8070 in your browser"
echo "   2. Create database with Thai localization"
echo "   3. Run: ./configure_thai_business.py for auto-configuration"
echo ""
echo "🛑 To stop: podman-compose down"
echo "🔄 To restart: podman-compose restart"
echo "📊 View logs: podman-compose logs -f"
echo ""
