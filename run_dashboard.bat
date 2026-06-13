@echo off
rem Launch Streamlit in a new window (headless) and open the browser once
start "Streamlit" cmd /c "streamlit run dashboard\dashboard_app.py --server.headless true"
timeout /t 3 >nul
start "" "http://localhost:8501"
