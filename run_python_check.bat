@echo off
cd /d C:\Users\imdee\ishelle
echo Current directory: %cd%
echo.
echo Running Python check_git_status.py...
python check_git_status.py
if %errorlevel% equ 0 (
    echo Python script executed successfully
) else (
    echo Python execution failed with error code: %errorlevel%
)
echo.
echo Checking for output file...
if exist git_status.txt (
    echo git_status.txt was created successfully
    type git_status.txt
) else (
    echo git_status.txt was not created
)
pause
