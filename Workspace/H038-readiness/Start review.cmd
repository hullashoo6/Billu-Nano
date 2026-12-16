@echo off
cd /d "%~dp0"
python -B desk38.py
if errorlevel 1 pause
