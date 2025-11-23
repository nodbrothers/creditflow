-- Создание расширения для UUID
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- База данных для Application Service уже создана в переменных окружения
-- Создаем схему для приложения
CREATE SCHEMA IF NOT EXISTS applications;

-- Создаем таблицу для заявок
CREATE TABLE IF NOT EXISTS applications.applications (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    client_first_name VARCHAR(100) NOT NULL,
    client_last_name VARCHAR(100) NOT NULL,
    client_email VARCHAR(150) NOT NULL,
    client_phone VARCHAR(20) NOT NULL,
    passport_number VARCHAR(20) NOT NULL,
    income_amount DECIMAL(15,2) NOT NULL,
    requested_amount DECIMAL(15,2) NOT NULL,
    loan_term INTEGER NOT NULL,
    status VARCHAR(50) DEFAULT 'NEW',
    scoring_score INTEGER,
    final_decision VARCHAR(50),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Индексы для оптимизации
CREATE INDEX IF NOT EXISTS idx_applications_status ON applications.applications(status);
CREATE INDEX IF NOT EXISTS idx_applications_created_at ON applications.applications(created_at);

-- Таблица для истории статусов
CREATE TABLE IF NOT EXISTS applications.application_status_history (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    application_id UUID NOT NULL REFERENCES applications.applications(id),
    status VARCHAR(50) NOT NULL,
    changed_at TIMESTAMP DEFAULT NOW(),
    reason TEXT
);

-- Тестовые данные (опционально)
INSERT INTO applications.applications (
    client_first_name, client_last_name, client_email, client_phone, 
    passport_number, income_amount, requested_amount, loan_term, status
) VALUES 
    ('Иван', 'Петров', 'ivan@mail.com', '+79161234567', '4510123456', 100000, 500000, 24, 'NEW'),
    ('Мария', 'Сидорова', 'maria@mail.com', '+79161234568', '4510123457', 150000, 300000, 12, 'NEW')
ON CONFLICT DO NOTHING;