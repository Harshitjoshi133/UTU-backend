"""
Simple dependency installer for UTU Backend
Works on Windows without requiring C compiler
"""
import subprocess
import sys

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")
        return False

def main():
    print("🚀 Installing UTU Backend Dependencies")
    print("=" * 50)
    
    # Core dependencies (required)
    core_packages = [
        "fastapi==0.104.1",
        "uvicorn==0.24.0", 
        "pydantic==2.5.0",
        "python-jose[cryptography]==3.3.0",
        "passlib[bcrypt]==1.7.4",
        "python-multipart==0.0.6",
        "python-dotenv==1.0.0",
        "httpx==0.25.2"
    ]
    
    # Optional blockchain dependencies
    blockchain_packages = [
        "eth-account==0.8.0",
        "eth-hash[pycryptodome]==0.5.2", 
        "hexbytes==0.3.1",
        "requests==2.31.0"
    ]
    
    print("\n📦 Installing core dependencies...")
    core_success = 0
    for package in core_packages:
        if install_package(package):
            core_success += 1
    
    print(f"\n✅ Core packages: {core_success}/{len(core_packages)} installed")
    
    print("\n🔗 Installing blockchain dependencies...")
    blockchain_success = 0
    for package in blockchain_packages:
        if install_package(package):
            blockchain_success += 1
    
    print(f"\n✅ Blockchain packages: {blockchain_success}/{len(blockchain_packages)} installed")
    
    if core_success == len(core_packages):
        print("\n🎉 Installation completed successfully!")
        print("\nNext steps:")
        print("1. Copy .env.example to .env")
        print("2. Run: python run_server.py")
        print("3. Test: python scripts/test_registration.py")
        print("4. Visit: http://localhost:8000/docs")
    else:
        print("\n⚠️  Some core packages failed to install.")
        print("The system will run in simulation mode.")
    
    print(f"\nBlockchain features: {'✅ Available' if blockchain_success > 2 else '⚠️  Limited (simulation mode)'}")

if __name__ == "__main__":
    main()