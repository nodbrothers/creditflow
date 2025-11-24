#!/bin/bash

echo "📝 Creating Kafka topics for CreditFlow..."

docker exec kafka kafka-topics --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --topic application.created \
  --partitions 3 \
  --replication-factor 1

docker exec kafka kafka-topics --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --topic application.scored \
  --partitions 3 \
  --replication-factor 1

docker exec kafka kafka-topics --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --topic antifraud.checked \
  --partitions 3 \
  --replication-factor 1

docker exec kafka kafka-topics --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --topic validation.checked \
  --partitions 3 \
  --replication-factor 1

docker exec kafka kafka-topics --create --if-not-exists \
  --bootstrap-server localhost:9092 \
  --topic decision.made \
  --partitions 3 \
  --replication-factor 1

echo "✅ Kafka topics created successfully!"
echo ""
echo "📋 Topics list:"
docker exec kafka kafka-topics --list --bootstrap-server localhost:9092