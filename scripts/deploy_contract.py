"""
Script to deploy TouristRegistry smart contract to Polygon Amoy testnet
"""
import json
from web3 import Web3
from solcx import compile_source, install_solc
import os
from dotenv import load_dotenv

load_dotenv()

def compile_contract():
    """Compile the Solidity contract"""
    
    # Install solidity compiler
    install_solc('0.8.19')
    
    # Read contract source
    with open('contracts/TouristRegistry.sol', 'r') as file:
        contract_source = file.read()
    
    # Compile contract
    compiled_sol = compile_source(contract_source)
    
    # Get contract interface
    contract_id, contract_interface = compiled_sol.popitem()
    
    return contract_interface

def deploy_contract():
    """Deploy contract to Polygon Amoy testnet"""
    
    # Connect to Polygon Amoy
    rpc_url = os.getenv('POLYGON_RPC_URL', 'https://rpc-amoy.polygon.technology/')
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    
    if not w3.is_connected():
        print("❌ Failed to connect to Polygon network")
        return None
    
    print("✅ Connected to Polygon Amoy testnet")
    
    # Get account from private key
    private_key = os.getenv('PRIVATE_KEY')
    if not private_key:
        print("❌ PRIVATE_KEY not found in environment variables")
        return None
    
    account = w3.eth.account.from_key(private_key)
    print(f"📝 Deploying from account: {account.address}")
    
    # Check balance
    balance = w3.eth.get_balance(account.address)
    print(f"💰 Account balance: {w3.from_wei(balance, 'ether')} MATIC")
    
    if balance == 0:
        print("❌ Insufficient balance. Get test MATIC from https://faucet.polygon.technology/")
        return None
    
    # Compile contract
    print("🔨 Compiling contract...")
    contract_interface = compile_contract()
    
    # Create contract instance
    contract = w3.eth.contract(
        abi=contract_interface['abi'],
        bytecode=contract_interface['bytecode']
    )
    
    # Build deployment transaction
    print("🚀 Deploying contract...")
    transaction = contract.constructor().build_transaction({
        'from': account.address,
        'nonce': w3.eth.get_transaction_count(account.address),
        'gas': 2000000,
        'gasPrice': w3.to_wei('30', 'gwei')
    })
    
    # Sign and send transaction
    signed_txn = w3.eth.account.sign_transaction(transaction, private_key)
    tx_hash = w3.eth.send_raw_transaction(signed_txn.rawTransaction)
    
    print(f"📋 Transaction hash: {tx_hash.hex()}")
    print("⏳ Waiting for transaction receipt...")
    
    # Wait for transaction receipt
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    
    if receipt.status == 1:
        print("✅ Contract deployed successfully!")
        print(f"📍 Contract address: {receipt.contractAddress}")
        print(f"⛽ Gas used: {receipt.gasUsed}")
        
        # Save deployment info
        deployment_info = {
            "contract_address": receipt.contractAddress,
            "transaction_hash": tx_hash.hex(),
            "deployer_address": account.address,
            "gas_used": receipt.gasUsed,
            "network": "Polygon Amoy Testnet",
            "abi": contract_interface['abi']
        }
        
        with open('deployment_info.json', 'w') as f:
            json.dump(deployment_info, f, indent=2)
        
        print("💾 Deployment info saved to deployment_info.json")
        
        # Update .env file
        env_content = f"""
# Add this to your .env file:
CONTRACT_ADDRESS={receipt.contractAddress}
"""
        print(env_content)
        
        return receipt.contractAddress
    else:
        print("❌ Contract deployment failed!")
        return None

if __name__ == "__main__":
    print("🏗️  UTU Tourist Registry Contract Deployment")
    print("=" * 50)
    
    contract_address = deploy_contract()
    
    if contract_address:
        print("\n🎉 Deployment completed successfully!")
        print(f"Contract Address: {contract_address}")
        print("\nNext steps:")
        print("1. Add CONTRACT_ADDRESS to your .env file")
        print("2. Verify contract on PolygonScan")
        print("3. Test the registration endpoints")
    else:
        print("\n💥 Deployment failed. Please check the errors above.")