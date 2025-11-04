"""
Test script for tourist registration and blockchain verification
"""
import asyncio
import httpx
import json

BASE_URL = "http://localhost:8000"

async def test_registration():
    """Test tourist registration endpoint"""
    
    print("🧪 Testing Tourist Registration System")
    print("=" * 50)
    
    # Test data
    test_tourist = {
        "name": "Rahul Sharma",
        "aadhar_number": "123456789012",
        "phone": "9876543210",
        "emergency_contact": "9123456789",
        "itinerary": "Delhi -> Agra -> Jaipur (Golden Triangle Tour)"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            # Test health endpoint
            print("1️⃣ Testing health endpoint...")
            health_response = await client.get(f"{BASE_URL}/health")
            print(f"Health Status: {health_response.json()}")
            
            # Test registration
            print("\n2️⃣ Testing tourist registration...")
            registration_response = await client.post(
                f"{BASE_URL}/api/v1/register",
                json=test_tourist
            )
            
            if registration_response.status_code == 200:
                registration_data = registration_response.json()
                print("✅ Registration successful!")
                print(f"Digital ID: {registration_data['digital_id']}")
                print(f"Transaction Hash: {registration_data['transaction_hash']}")
                
                digital_id = registration_data['digital_id']
                
                # Test verification
                print("\n3️⃣ Testing digital ID verification...")
                verification_response = await client.get(
                    f"{BASE_URL}/api/v1/verify/{digital_id}"
                )
                
                if verification_response.status_code == 200:
                    verification_data = verification_response.json()
                    print("✅ Verification successful!")
                    print(f"Verified: {verification_data['verified']}")
                    if verification_data['tourist_data']:
                        print(f"Tourist Name: {verification_data['tourist_data'].get('name', 'N/A')}")
                else:
                    print(f"❌ Verification failed: {verification_response.text}")
                
                # Test invalid digital ID
                print("\n4️⃣ Testing invalid digital ID...")
                invalid_response = await client.get(
                    f"{BASE_URL}/api/v1/verify/invalid_id_123"
                )
                invalid_data = invalid_response.json()
                print(f"Invalid ID Result: {invalid_data['verified']} (Expected: False)")
                
            else:
                print(f"❌ Registration failed: {registration_response.text}")
                
        except Exception as e:
            print(f"❌ Test failed with error: {str(e)}")

async def test_multiple_registrations():
    """Test multiple tourist registrations"""
    
    print("\n🔄 Testing Multiple Registrations")
    print("=" * 40)
    
    tourists = [
        {
            "name": "Priya Patel",
            "aadhar_number": "987654321098",
            "phone": "8765432109",
            "emergency_contact": "9876543210",
            "itinerary": "Mumbai -> Goa -> Bangalore"
        },
        {
            "name": "Amit Kumar",
            "aadhar_number": "456789012345",
            "phone": "7654321098",
            "emergency_contact": "8765432109",
            "itinerary": "Kolkata -> Darjeeling -> Sikkim"
        }
    ]
    
    async with httpx.AsyncClient() as client:
        for i, tourist in enumerate(tourists, 1):
            print(f"\n{i}️⃣ Registering {tourist['name']}...")
            
            try:
                response = await client.post(
                    f"{BASE_URL}/api/v1/register",
                    json=tourist
                )
                
                if response.status_code == 200:
                    data = response.json()
                    print(f"✅ {tourist['name']} registered successfully!")
                    print(f"   Digital ID: {data['digital_id'][:16]}...")
                else:
                    print(f"❌ Failed to register {tourist['name']}: {response.text}")
                    
            except Exception as e:
                print(f"❌ Error registering {tourist['name']}: {str(e)}")

async def test_validation():
    """Test input validation"""
    
    print("\n🔍 Testing Input Validation")
    print("=" * 30)
    
    invalid_cases = [
        {
            "name": "Invalid Aadhar",
            "data": {
                "name": "Test User",
                "aadhar_number": "12345",  # Too short
                "phone": "9876543210",
                "emergency_contact": "9123456789",
                "itinerary": "Test itinerary"
            }
        },
        {
            "name": "Invalid Phone",
            "data": {
                "name": "Test User",
                "aadhar_number": "123456789012",
                "phone": "1234567890",  # Doesn't start with 6-9
                "emergency_contact": "9123456789",
                "itinerary": "Test itinerary"
            }
        }
    ]
    
    async with httpx.AsyncClient() as client:
        for case in invalid_cases:
            print(f"\n🧪 Testing {case['name']}...")
            
            try:
                response = await client.post(
                    f"{BASE_URL}/api/v1/register",
                    json=case['data']
                )
                
                if response.status_code == 400:
                    print(f"✅ Validation working: {response.json()['detail']}")
                else:
                    print(f"❌ Validation failed: Expected 400, got {response.status_code}")
                    
            except Exception as e:
                print(f"❌ Error testing {case['name']}: {str(e)}")

if __name__ == "__main__":
    print("🚀 Starting UTU Registration System Tests")
    print("Make sure the server is running on http://localhost:8000")
    print()
    
    asyncio.run(test_registration())
    asyncio.run(test_multiple_registrations())
    asyncio.run(test_validation())
    
    print("\n🏁 All tests completed!")
    print("\nTo run the server:")
    print("cd UTU-backend")
    print("python -m uvicorn app.main:app --reload")