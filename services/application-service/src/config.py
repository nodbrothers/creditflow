from pydantic import BaseModel
from typing import Optional

class Settings(BaseModel):
    app_name: str = "CreditFlow Application Service"
    debug: bool = True
    
    # Database
    postgres_host: str = "postgres-applications"
    postgres_port: int = 5432
    postgres_db: str = "applications_db"
    postgres_user: str = "creditflow_user"
    postgres_password: str = "creditflow_pass"
    
    # Kafka
    kafka_bootstrap_servers: str = "kafka:9092"
    
    @property
    def database_url(self) -> str:
        return f"postgresql://{self.postgres_user}:{self.postgres_password}@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"

settings = Settings()