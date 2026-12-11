@echo off
cd /d C:\Users\imdee\ishelle
echo Current directory: %cd%
echo.

echo === Running git add ===
git add app.py
if %errorlevel% equ 0 (echo git add succeeded) else (echo git add failed)
echo.

echo === Running git commit ===
git commit -m "Fix: Complete working app.py with Gemini integration"
if %errorlevel% equ 0 (echo git commit succeeded) else (echo git commit failed)
echo.

echo === Running git push ===
git push origin main
if %errorlevel% equ 0 (echo git push succeeded) else (echo git push failed)
echo.

echo All git commands completed!
pause
