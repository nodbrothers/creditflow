from pydantic import BaseModel, validator
from typing import Optional
from uuid import UUID
from datetime import datetime

class ApplicationCreate(BaseModel):
    client_first_name: str
    client_last_name: str
    client_email: str  # ← ИЗМЕНИТЕ EmailStr на str
    client_phone: str
    passport_number: str
    income_amount: float
    requested_amount: float
    loan_term: int
    
    @validator('income_amount', 'requested_amount')
    def validate_amount(cls, v):
        if v <= 0:
            raise ValueError('Amount must be positive')
        return v
    
    @validator('loan_term')
    def validate_loan_term(cls, v):
        if v <= 0 or v > 60:
            raise ValueError('Loan term must be between 1 and 60 months')
        return v
    
    @validator('client_email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email format')
        return v

class ApplicationResponse(BaseModel):
    id: UUID
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True