# UTU Backend - Urban Tourist Unity

A FastAPI-based backend system for tourist registration and blockchain identity verification using Polygon network.

## 🏗️ Architecture

```
UTU Backend System
├── FastAPI Server (Registration & APIs)
├── Blockchain Service (Polygon Integration)
├── Smart Contract (Tourist Registry)
├── Authentication (JWT)
└── Validation & Security
```

## 🚀 Features

- **Blockchain Registration**: Register tourists on Polygon Amoy testnet
- **Digital Identity**: Generate unique, verifiable digital IDs
- **Privacy Protection**: Hash Aadhar numbers for privacy
- **JWT Authentication**: Secure API access
- **Input Validation**: Comprehensive data validation
- **Real-time Verification**: Instant blockchain verification

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/register` | Register new tourist |
| `POST` | `/api/v1/verify` | Verify digital ID |
| `GET` | `/api/v1/verify/{id}` | Verify via GET |
| `GET` | `/api/v1/profile` | Get tourist profile |
| `GET` | `/health` | Health check |
| `GET` | `/docs` | API documentation |

## 🛠️ Setup Instructions

### 1. Install Dependencies

```bash
cd UTU-backend
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
cp .env.example .env
```

Edit `.env` file:
```env
# Blockchain Configuration
POLYGON_RPC_URL=https://rpc-amoy.polygon.technology/
PRIVATE_KEY=your_private_key_here
CONTRACT_ADDRESS=your_deployed_contract_address

# JWT Configuration
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 3. Deploy Smart Contract (Optional)

```bash
# Install additional dependencies for deployment
pip install py-solc-x

# Deploy contract
python scripts/deploy_contract.py
```

### 4. Run Server

```bash
# Method 1: Using the run script
python run_server.py

# Method 2: Using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Test the System

```bash
python scripts/test_registration.py
```

## 🔗 Blockchain Integration

### Smart Contract Features

- **Tourist Registration**: Store encrypted tourist data
- **Identity Verification**: Verify tourist authenticity
- **Privacy Protection**: Hash sensitive information
- **Immutable Records**: Blockchain-based proof

### Contract Address
- **Network**: Polygon Amoy Testnet
- **Contract**: `TouristRegistry.sol`
- **Features**: Registration, Verification, Status Management

## 📊 API Usage Examples

### Register Tourist

```bash
curl -X POST "http://localhost:8000/api/v1/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Rahul Sharma",
    "aadhar_number": "123456789012",
    "phone": "9876543210",
    "emergency_contact": "9123456789",
    "itinerary": "Delhi -> Agra -> Jaipur"
  }'
```

**Response:**
```json
{
  "success": true,
  "message": "Tourist registered successfully on blockchain",
  "digital_id": "a1b2c3d4e5f6...",
  "transaction_hash": "0x1234567890abcdef...",
  "blockchain_address": "0xabcdef1234567890..."
}
```

### Verify Digital ID

```bash
curl "http://localhost:8000/api/v1/verify/a1b2c3d4e5f6..."
```

**Response:**
```json
{
  "success": true,
  "verified": true,
  "tourist_data": {
    "name": "Rahul Sharma",
    "timestamp": 1699123456,
    "is_active": true
  },
  "message": "Verification completed successfully"
}
```

## 🔒 Security Features

- **Aadhar Hashing**: Privacy-preserving identity verification
- **JWT Authentication**: Secure API access
- **Input Validation**: Comprehensive data validation
- **Blockchain Immutability**: Tamper-proof records
- **CORS Protection**: Configurable cross-origin requests

## 🧪 Testing

The system includes comprehensive tests:

- **Registration Tests**: Valid/invalid data scenarios
- **Verification Tests**: Blockchain verification
- **Validation Tests**: Input validation rules
- **Multiple Users**: Concurrent registration testing

## 📁 Project Structure

```
UTU-backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── models.py            # Pydantic models
│   ├── blockchain.py        # Blockchain service
│   ├── auth.py              # JWT authentication
│   └── routes/
│       ├── __init__.py
│       └── registration.py  # Registration endpoints
├── contracts/
│   └── TouristRegistry.sol  # Smart contract
├── scripts/
│   ├── deploy_contract.py   # Contract deployment
│   └── test_registration.py # API testing
├── requirements.txt         # Dependencies
├── .env.example            # Environment template
├── run_server.py           # Server runner
└── README.md               # Documentation
```

## 🌐 Development Mode

For development without blockchain:
- System automatically simulates blockchain operations
- Generates fake transaction hashes
- Enables rapid testing and development

## 🚀 Production Deployment

1. **Get Polygon MATIC**: Fund your wallet with test MATIC
2. **Deploy Contract**: Use `deploy_contract.py`
3. **Configure Environment**: Set real blockchain credentials
4. **Run Server**: Deploy on cloud platform
5. **Monitor**: Use health endpoint for monitoring

## 📞 API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation with Swagger UI.

## 🎯 Next Steps

1. **AI Integration**: Add anomaly detection endpoints
2. **Geo-fencing**: Implement location tracking APIs
3. **Panic Button**: Add emergency alert system
4. **Chatbot**: Integrate Gemini API for tourism help
5. **Admin Dashboard**: Build React frontend
6. **Notifications**: Add FCM push notifications

## 🤝 Contributing

This is a hackathon project for Urban Tourist Unity system. The registration and blockchain components are now complete and ready for integration with other modules.
