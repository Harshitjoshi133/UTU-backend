from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.routes.registration import router as registration_router
from app.config import settings
import uvicorn

# Create FastAPI app
app = FastAPI(
    title="UTU Backend - Urban Tourist Unity",
    description="Backend API for Tourist Safety and Blockchain Identity System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(registration_router)

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "UTU Backend API - Urban Tourist Unity",
        "version": "1.0.0",
        "status": "active",
        "endpoints": {
            "registration": "/api/v1/register",
            "verification": "/api/v1/verify",
            "profile": "/api/v1/profile",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "blockchain_configured": bool(settings.CONTRACT_ADDRESS and settings.PRIVATE_KEY),
        "polygon_rpc": settings.POLYGON_RPC_URL
    }

@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"message": "Endpoint not found", "status": "error"}
    )

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"message": "Internal server error", "status": "error"}
    )

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=True
    )