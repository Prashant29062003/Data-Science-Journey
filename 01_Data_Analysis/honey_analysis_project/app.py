import streamlit as st
from src.data_processor import load_honey_data

# Set Page Config for a professional look
st.set_page_config(page_title="US Honey Production Dashboard", layout="wide")

st.title("🍯 US Honey Production Analytics")

# Load data using the cached function
df = load_honey_data()

# Logic for Metrics
total_prod = df['production'].sum()
total_states = df['state'].nunique()
avg_prod = df['production'].mean()

max_state_info = df.groupby('state')['production'].sum()
max_state = max_state_info.idxmax()
max_value = max_state_info.max()
min_value = max_state_info.min()

# Layout: Row 1
col1, col2, col3 = st.columns(3)
col1.metric("Total Production", f"{total_prod:,.0f} lbs")
col2.metric("Total States", total_states)
col3.metric("Avg Production/Record", f"{avg_prod:,.2f} lbs")

# Layout: Row 2
col4, col5, col6 = st.columns(3)
col4.metric("Top Producing State", max_state)
col5.metric("Highest State Total", f"{max_value:,.0f}")
col6.metric("Lowest State Total", f"{min_value:,.0f}")

st.divider()
st.info("Use the sidebar to navigate to detailed State or Stock insights.")