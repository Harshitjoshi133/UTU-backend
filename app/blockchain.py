import hashlib
import json
from typing import Optional, Dict, Any
from app.config import settings
import time

# Try to import web3, fallback to simulation mode if not available
try:
    from web3 import Web3
    WEB3_AVAILABLE = True
except ImportError:
    WEB3_AVAILABLE = False
    print("⚠️  Web3 not available - running in simulation mode")

class BlockchainService:
    def __init__(self):
        self.private_key = settings.PRIVATE_KEY
        self.contract_address = settings.CONTRACT_ADDRESS
        self.simulation_mode = not WEB3_AVAILABLE or not settings.CONTRACT_ADDRESS
        
        if WEB3_AVAILABLE and not self.simulation_mode:
            try:
                self.w3 = Web3(Web3.HTTPProvider(settings.POLYGON_RPC_URL))
                if not self.w3.is_connected():
                    print("⚠️  Cannot connect to blockchain - using simulation mode")
                    self.simulation_mode = True
            except Exception as e:
                print(f"⚠️  Blockchain connection failed: {e} - using simulation mode")
                self.simulation_mode = True
        else:
            self.w3 = None
        
        # Simple contract ABI for tourist registration
        self.contract_abi = [
            {
                "inputs": [
                    {"name": "_touristHash", "type": "bytes32"},
                    {"name": "_touristData", "type": "string"}
                ],
                "name": "registerTourist",
                "outputs": [{"name": "", "type": "bool"}],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            {
                "inputs": [{"name": "_touristHash", "type": "bytes32"}],
                "name": "getTourist",
                "outputs": [
                    {"name": "data", "type": "string"},
                    {"name": "timestamp", "type": "uint256"},
                    {"name": "isActive", "type": "bool"}
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [{"name": "_touristHash", "type": "bytes32"}],
                "name": "verifyTourist",
                "outputs": [{"name": "", "type": "bool"}],
                "stateMutability": "view",
                "type": "function"
            }
        ]
        
        if self.w3 and self.contract_address and not self.simulation_mode:
            try:
                self.contract = self.w3.eth.contract(
                    address=self.contract_address,
                    abi=self.contract_abi
                )
            except Exception as e:
                print(f"⚠️  Contract initialization failed: {e}")
                self.simulation_mode = True
    
    def generate_aadhar_hash(self, aadhar_number: str) -> str:
        """Generate privacy-preserving hash of Aadhar number"""
        salt = "UTU_TOURIST_SALT_2024"
        return hashlib.sha256(f"{aadhar_number}{salt}".encode()).hexdigest()
    
    def generate_digital_id(self, name: str, aadhar_hash: str) -> str:
        """Generate unique digital ID for tourist"""
        timestamp = str(int(time.time()))
        data = f"{name}{aadhar_hash}{timestamp}"
        return hashlib.sha256(data.encode()).hexdigest()
    
    def prepare_tourist_data(self, registration_data: dict) -> dict:
        """Prepare tourist data for blockchain storage"""
        aadhar_hash = self.generate_aadhar_hash(registration_data["aadhar_number"])
        digital_id = self.generate_digital_id(registration_data["name"], aadhar_hash)
        
        tourist_data = {
            "name": registration_data["name"],
            "aadhar_hash": aadhar_hash,
            "phone": registration_data["phone"],
            "emergency_contact": registration_data["emergency_contact"],
            "itinerary": registration_data.get("itinerary", ""),
            "timestamp": int(time.time()),
            "digital_id": digital_id
        }
        
        return tourist_data
    
    async def register_tourist_on_blockchain(self, tourist_data: dict) -> Dict[str, Any]:
        """Register tourist on Polygon blockchain"""
        try:
            if self.simulation_mode:
                # Simulate blockchain registration for development
                return await self._simulate_blockchain_registration(tourist_data)
            
            # Convert digital_id to bytes32 for contract
            digital_id_bytes = Web3.keccak(text=tourist_data["digital_id"])
            
            # Prepare data string for blockchain
            blockchain_data = json.dumps({
                "name": tourist_data["name"],
                "aadhar_hash": tourist_data["aadhar_hash"],
                "phone": tourist_data["phone"],
                "emergency_contact": tourist_data["emergency_contact"],
                "itinerary": tourist_data["itinerary"],
                "timestamp": tourist_data["timestamp"]
            })
            
            # Get account from private key
            account = self.w3.eth.account.from_key(self.private_key)
            
            # Build transaction
            transaction = self.contract.functions.registerTourist(
                digital_id_bytes,
                blockchain_data
            ).build_transaction({
                'from': account.address,
                'nonce': self.w3.eth.get_transaction_count(account.address),
                'gas': 200000,
                'gasPrice': self.w3.to_wei('20', 'gwei')
            })
            
            # Sign and send transaction
            signed_txn = self.w3.eth.account.sign_transaction(transaction, self.private_key)
            tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
            
            # Wait for transaction receipt
            receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
            
            return {
                "success": True,
                "transaction_hash": receipt.transactionHash.hex(),
                "digital_id": tourist_data["digital_id"],
                "blockchain_address": account.address,
                "gas_used": receipt.gasUsed
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "digital_id": tourist_data["digital_id"]
            }
    
    async def _simulate_blockchain_registration(self, tourist_data: dict) -> Dict[str, Any]:
        """Simulate blockchain registration for development/testing"""
        # Generate a fake transaction hash
        fake_tx_hash = hashlib.sha256(
            f"{tourist_data['digital_id']}{time.time()}".encode()
        ).hexdigest()
        
        return {
            "success": True,
            "transaction_hash": f"0x{fake_tx_hash}",
            "digital_id": tourist_data["digital_id"],
            "blockchain_address": "0x" + "0" * 40,  # Fake address
            "gas_used": 150000,
            "simulated": True
        }
    
    async def verify_tourist(self, digital_id: str) -> Dict[str, Any]:
        """Verify tourist identity on blockchain"""
        try:
            if self.simulation_mode:
                # Simulate verification for development
                return await self._simulate_verification(digital_id)
            
            digital_id_bytes = Web3.keccak(text=digital_id)
            
            # Call contract to verify tourist
            is_verified = self.contract.functions.verifyTourist(digital_id_bytes).call()
            
            if is_verified:
                # Get tourist data
                tourist_data, timestamp, is_active = self.contract.functions.getTourist(
                    digital_id_bytes
                ).call()
                
                return {
                    "success": True,
                    "verified": True,
                    "tourist_data": json.loads(tourist_data),
                    "timestamp": timestamp,
                    "is_active": is_active
                }
            else:
                return {
                    "success": True,
                    "verified": False,
                    "message": "Tourist not found on blockchain"
                }
                
        except Exception as e:
            return {
                "success": False,
                "verified": False,
                "error": str(e)
            }
    
    async def _simulate_verification(self, digital_id: str) -> Dict[str, Any]:
        """Simulate verification for development"""
        # In a real implementation, this would check a local database
        # For now, we'll assume all digital IDs are valid if they're 64 chars hex
        if len(digital_id) == 64 and all(c in '0123456789abcdef' for c in digital_id.lower()):
            return {
                "success": True,
                "verified": True,
                "tourist_data": {
                    "name": "Simulated Tourist",
                    "timestamp": int(time.time()),
                    "is_active": True
                },
                "simulated": True
            }
        else:
            return {
                "success": True,
                "verified": False,
                "message": "Invalid digital ID format"
            }

# Global blockchain service instance
blockchain_service = BlockchainService()