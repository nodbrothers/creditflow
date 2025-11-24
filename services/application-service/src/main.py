from fastapi import FastAPI
from src.api.endpoints import applications
from src.database.session import engine, Base
from src.config import settings

# Создаем таблицы в базе данных
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    description="Credit Application Processing System",
    version="1.0.0"
)

# Подключаем роутеры
app.include_router(applications.router, prefix="/api", tags=["applications"])

@app.get("/")
async def root():
    return {"message": "CreditFlow Application Service is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)