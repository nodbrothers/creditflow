from sqlalchemy.orm import Session
from uuid import uuid4
from datetime import datetime
from src.models.application import Application, ApplicationStatusHistory
from src.schemas.application import ApplicationCreate
from src.services.kafka_producer import KafkaProducer

class ApplicationService:
    def __init__(self, db: Session):
        self.db = db
        self.kafka_producer = KafkaProducer()
    
    def create_application(self, application_data: ApplicationCreate) -> Application:
        # Создаем заявку
        db_application = Application(
            **application_data.dict(),
            status="NEW"
        )
        
        self.db.add(db_application)
        
        # Создаем запись в истории статусов
        history = ApplicationStatusHistory(
            application_id=db_application.id,
            status="NEW",
            reason="Application created"
        )
        self.db.add(history)
        
        self.db.commit()
        self.db.refresh(db_application)
        
        # Отправляем событие в Kafka
        event_data = {
            "event_id": uuid4(),
            "event_type": "application.created",
            "event_version": "1.0",
            "timestamp": datetime.utcnow(),
            "data": {
                "application_id": str(db_application.id),
                "client_data": application_data.dict(),
                "metadata": {
                    "source": "web",
                    "created_at": db_application.created_at.isoformat()
                }
            }
        }
        
        self.kafka_producer.send_application_created(event_data)
        
        return db_application
    
    def get_application(self, application_id: str) -> Application:
        return self.db.query(Application).filter(Application.id == application_id).first()