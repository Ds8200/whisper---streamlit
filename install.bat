@echo off
echo ===============================
echo Creating virtual environment...
echo ===============================
python -m venv venv

echo.
echo ===============================
echo Activating virtual environment...
echo ===============================
call venv\Scripts\activate

echo.
echo ===============================
echo Installing packages from requirements.txt...
echo ===============================
python.exe -m pip install --upgrade pip
pip install -r requirements.txt

echo.
echo ===============================
echo Installation complete!
echo ===============================
echo To run the project, execute: run.bat
pause
