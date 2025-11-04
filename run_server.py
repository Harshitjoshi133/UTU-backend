"""
Simple script to run the UTU backend server
"""
import uvicorn
from app.config import settings

if __name__ == "__main__":
    print("🚀 Starting UTU Backend Server")
    print(f"📍 Host: {settings.API_HOST}")
    print(f"🔌 Port: {settings.API_PORT}")
    print(f"🌐 Blockchain: {settings.POLYGON_RPC_URL}")
    print("📚 API Docs: http://localhost:8000/docs")
    print("=" * 50)
    
    uvicorn.run(
        "app.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True,
        log_level="info"
    )