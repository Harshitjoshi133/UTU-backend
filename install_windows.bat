@echo off
echo Installing UTU Backend Dependencies for Windows...
echo ================================================

echo.
echo 1. Installing basic dependencies...
pip install fastapi==0.104.1
pip install uvicorn==0.24.0
pip install pydantic==2.5.0
pip install python-jose[cryptography]==3.3.0
pip install passlib[bcrypt]==1.7.4
pip install python-multipart==0.0.6
pip install python-dotenv==1.0.0
pip install httpx==0.25.2

echo.
echo 2. Installing blockchain dependencies (optional)...
pip install eth-account==0.8.0
pip install eth-hash[pycryptodome]==0.5.2
pip install hexbytes==0.3.1
pip install requests==2.31.0

echo.
echo ✅ Installation completed!
echo.
echo To run the server:
echo python run_server.py
echo.
echo To test the system:
echo python scripts/test_registration.py
echo.
pause