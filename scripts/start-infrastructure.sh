#!/bin/bash

echo "🚀 Starting CreditFlow infrastructure..."

# Проверяем наличие docker-compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ docker-compose not found. Please install Docker and docker-compose"
    exit 1
fi

# Копируем .env.example если .env не существует
if [ ! -f .env ]; then
    echo "📝 Creating .env file from .env.example"
    cp .env.example .env
fi

# Поднимаем инфраструктуру
docker-compose up -d

echo "✅ Infrastructure started successfully!"
echo ""
echo "📊 Services:"
echo "   Kafka UI: http://localhost:8081"
echo "   Keycloak: http://localhost:8080"
echo "   PostgreSQL Applications: localhost:5432"
echo "   PostgreSQL Scoring: localhost:5433"
echo "   Redis: localhost:6379"