import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title='Minimal Streamlit App', layout='centered')

st.title('Minimal Streamlit App — From Scratch')

data_path = Path(__file__).parent / 'data' / 'sample_ecommerce_data.csv'

if data_path.exists():
    df = pd.read_csv(data_path, parse_dates=['session_date'])
    st.write('Loaded dataset with', len(df), 'rows')
    st.dataframe(df.head())
else:
    st.info('No sample dataset found at data/sample_ecommerce_data.csv.')
    st.write('You can generate sample data with:')
    st.code('python scripts/generate_sample_data.py')

st.markdown('Simple KPI example:')
if data_path.exists():
    orders = df[df['ordered'] == 1]
    total_revenue = orders['order_value'].sum()
    total_orders = len(orders)
    st.metric('Total Revenue', f"${total_revenue:,.0f}")
    st.metric('Total Orders', total_orders)
