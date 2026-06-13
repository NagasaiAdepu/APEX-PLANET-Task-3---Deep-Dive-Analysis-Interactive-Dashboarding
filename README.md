# Task 3: Deep-Dive Analysis & Interactive Dashboard

## Project Structure
- `data/`: sample dataset and RFM segment exports.
- `notebooks/task3_deep_dive_analysis.ipynb`: Jupyter notebook with KPI definitions, deep-dive analysis, cohort analysis, and RFM segmentation.
- `dashboard/dashboard_app.py`: Streamlit dashboard application.
- `reports/task3_report.md`: written business analysis report.
- `reports/linkedin_demo_outline.md`: 5-7 minute LinkedIn demo script and outline.
- `scripts/generate_sample_data.py`: sample data generator and RFM export.

## Setup Instructions
1. Install required packages:
   ```powershell
   python -m pip install pandas numpy plotly streamlit
   ```
2. Generate the sample dataset:
   ```powershell
   python .\scripts\generate_sample_data.py
   ```
5. Install from requirements and run minimal app (optional):
   ```powershell
   python -m pip install -r requirements.txt
   streamlit run streamlit_app.py
   ```
3. Open and run the notebook in Jupyter or VS Code to inspect the analysis and analytics pipeline.
4. Launch the dashboard from the project root:
   ```powershell
   streamlit run .\dashboard\dashboard_app.py
   ```

## Notes
- The sample dataset is saved to `data/sample_ecommerce_data.csv`.
- The dashboard loads the sample dataset and creates `data/rfm_segments.csv` automatically if needed.
- If you have a real dataset, replace `data/sample_ecommerce_data.csv` with your file and keep the same column schema.
- Use the `reports/` folder for the final markdown deliverable and the `notebooks/` folder for the analysis notebook.
