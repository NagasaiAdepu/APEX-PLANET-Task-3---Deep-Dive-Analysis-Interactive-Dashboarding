# Launch Streamlit in headless mode and open the browser once
Start-Process -FilePath "streamlit" -ArgumentList "run dashboard/dashboard_app.py --server.headless true" -WindowStyle Hidden
Start-Sleep -Seconds 3
Start-Process "http://localhost:8501"
