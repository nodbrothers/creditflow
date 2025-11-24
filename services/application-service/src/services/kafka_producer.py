from kafka import KafkaProducer
import json
from src.config import settings

class JSONEncoder(json.JSONEncoder):
    def default(self, obj):
        if hasattr(obj, 'isoformat'):
            return obj.isoformat()
        return super().default(obj)

class KafkaProducer:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=settings.kafka_bootstrap_servers,
            value_serializer=lambda v: json.dumps(v, cls=JSONEncoder).encode('utf-8'),
            acks='all',
            retries=3
        )
    
    def send_application_created(self, event_data: dict):
        future = self.producer.send(
            settings.kafka_application_topic,
            value=event_data
        )
        
        try:
            future.get(timeout=10)
            print(f"✅ Event sent to {settings.kafka_application_topic}")
        except Exception as e:
            print(f"❌ Failed to send event: {e}")
    
    def close(self):
        self.producer.close()