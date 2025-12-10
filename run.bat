@echo off
echo ===============================
echo Activating virtual environment...
echo ===============================
call venv\Scripts\activate

echo.
echo ===============================
echo Running Streamlit app...
echo ===============================
streamlit run main.py

pause
