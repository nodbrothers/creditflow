#!/bin/bash

echo "🔍 Checking CreditFlow infrastructure status..."

# Проверяем Docker Desktop
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker Desktop is not running. Please start Docker Desktop first."
    exit 1
fi

echo "✅ Docker Desktop is running"

# Проверяем контейнеры
echo ""
echo "📦 Container Status:"
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

# Проверяем топики Kafka
echo ""
echo "📝 Kafka Topics:"
docker exec kafka kafka-topics --list --bootstrap-server localhost:9092

# Проверяем подключение к PostgreSQL
echo ""
echo "🗄️ PostgreSQL Connections:"
if docker exec postgres-applications pg_isready -U creditflow_user; then
    echo "✅ PostgreSQL Applications: OK"
else
    echo "❌ PostgreSQL Applications: FAILED"
fi

echo ""
echo "🌐 Web Interfaces:"
echo "   Kafka UI:    http://localhost:8081"
echo "   Keycloak:    http://localhost:8080 (admin/admin)"
echo ""
echo "🔧 Development Tools:"
echo "   Offset Explorer: Use localhost:29092"