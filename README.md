# CreditFlow Infrastructure

## Быстрый старт

1. **Убедитесь, что у вас последняя версия репозитория**
2. **Запустите инфраструктуру:**
   bash
   chmod +x scripts/*.sh
   ./scripts/start-infrastructure.sh
3. **Создайте топики Kafka**:
    bash
    ./scripts/kafka-create-topics.sh

Доступ к сервисам

Kafka UI: http://localhost:8081
Keycloak: http://localhost:8080 (admin/admin)
PostgreSQL Applications: localhost:5432
PostgreSQL Scoring: localhost:5433
Redis: localhost:6379

Команды управления

# Запуск
./scripts/start-infrastructure.sh

# Остановка
./scripts/stop-infrastructure.sh

# Создание топиков Kafka
./scripts/kafka-create-topics.sh

# Просмотр логов
docker-compose logs -f [service_name]


## Практические шаги для выполнения:

1. **Создайте структуру папок** как показано выше
2. **Создайте все файлы** с содержимым из примеров
3. **Сделайте скрипты исполняемыми:**
   ```bash
   chmod +x scripts/*.sh

4. **Запустите инфраструктуру**:

./scripts/start-infrastructure.sh

5. **Создайте топики Kafka**

./scripts/kafka-create-topics.sh

6. **Проверьте, что все сервисы работают**: 

Откройте Kafka UI по http://localhost:8081