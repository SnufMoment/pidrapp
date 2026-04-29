@echo off
echo Installing dependencies...
pip install -r requirements.txt pyinstaller
echo Building .exe...
pyinstaller --onefile --windowed --name PidorApp main.py
echo.
echo SUCCESS: PidorApp.exe created in .\dist\
pause