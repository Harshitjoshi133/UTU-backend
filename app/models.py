from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class TouristRegistration(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    aadhar_number: str = Field(..., min_length=12, max_length=12)
    phone: str = Field(..., min_length=10, max_length=15)
    emergency_contact: str = Field(..., min_length=10, max_length=15)
    itinerary: Optional[str] = Field(None, max_length=500)

class TouristResponse(BaseModel):
    success: bool
    message: str
    digital_id: Optional[str] = None
    transaction_hash: Optional[str] = None
    blockchain_address: Optional[str] = None

class VerificationRequest(BaseModel):
    digital_id: str

class VerificationResponse(BaseModel):
    success: bool
    verified: bool
    tourist_data: Optional[dict] = None
    message: str

class BlockchainTourist(BaseModel):
    name: str
    aadhar_hash: str
    phone: str
    emergency_contact: str
    itinerary: str
    timestamp: int
    is_active: bool