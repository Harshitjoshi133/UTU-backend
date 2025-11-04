from fastapi import APIRouter, HTTPException, status, Depends
from app.models import TouristRegistration, TouristResponse, VerificationRequest, VerificationResponse
from app.blockchain import blockchain_service
from app.auth import create_access_token, verify_token
import re

router = APIRouter(prefix="/api/v1", tags=["Registration & Blockchain"])

def validate_aadhar(aadhar: str) -> bool:
    """Validate Aadhar number format"""
    return bool(re.match(r'^\d{12}$', aadhar))

def validate_phone(phone: str) -> bool:
    """Validate phone number format"""
    return bool(re.match(r'^[6-9]\d{9}$', phone))

@router.post("/register", response_model=TouristResponse)
async def register_tourist(registration: TouristRegistration):
    """
    Register a new tourist and create blockchain digital identity
    
    This endpoint:
    1. Validates tourist data
    2. Creates privacy-preserving Aadhar hash
    3. Generates unique digital ID
    4. Registers on Polygon blockchain
    5. Returns digital ID and transaction hash
    """
    try:
        # Validate Aadhar number
        if not validate_aadhar(registration.aadhar_number):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid Aadhar number format. Must be 12 digits."
            )
        
        # Validate phone numbers
        if not validate_phone(registration.phone):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid phone number format. Must be 10 digits starting with 6-9."
            )
        
        if not validate_phone(registration.emergency_contact):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid emergency contact format. Must be 10 digits starting with 6-9."
            )
        
        # Prepare tourist data for blockchain
        tourist_data = blockchain_service.prepare_tourist_data(registration.dict())
        
        # Register on blockchain
        blockchain_result = await blockchain_service.register_tourist_on_blockchain(tourist_data)
        
        if blockchain_result["success"]:
            # Create JWT token for the tourist
            access_token = create_access_token(
                data={"sub": blockchain_result["digital_id"], "type": "tourist"}
            )
            
            return TouristResponse(
                success=True,
                message="Tourist registered successfully on blockchain",
                digital_id=blockchain_result["digital_id"],
                transaction_hash=blockchain_result["transaction_hash"],
                blockchain_address=blockchain_result.get("blockchain_address")
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Blockchain registration failed: {blockchain_result.get('error', 'Unknown error')}"
            )
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )

@router.post("/verify", response_model=VerificationResponse)
async def verify_digital_id(verification: VerificationRequest):
    """
    Verify tourist digital ID on blockchain
    
    This endpoint:
    1. Takes digital ID as input
    2. Queries Polygon blockchain
    3. Returns verification status and tourist data
    """
    try:
        # Verify on blockchain
        verification_result = await blockchain_service.verify_tourist(verification.digital_id)
        
        if verification_result["success"]:
            return VerificationResponse(
                success=True,
                verified=verification_result["verified"],
                tourist_data=verification_result.get("tourist_data"),
                message="Verification completed successfully"
            )
        else:
            return VerificationResponse(
                success=False,
                verified=False,
                message=f"Verification failed: {verification_result.get('error', 'Unknown error')}"
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Verification failed: {str(e)}"
        )

@router.get("/verify/{digital_id}", response_model=VerificationResponse)
async def verify_digital_id_get(digital_id: str):
    """
    Verify tourist digital ID via GET request (for easy testing)
    """
    verification = VerificationRequest(digital_id=digital_id)
    return await verify_digital_id(verification)

@router.get("/profile")
async def get_tourist_profile(digital_id: str = Depends(verify_token)):
    """
    Get tourist profile (requires authentication)
    """
    try:
        verification_result = await blockchain_service.verify_tourist(digital_id)
        
        if verification_result["success"] and verification_result["verified"]:
            return {
                "success": True,
                "digital_id": digital_id,
                "profile": verification_result["tourist_data"]
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tourist profile not found"
            )
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch profile: {str(e)}"
        )