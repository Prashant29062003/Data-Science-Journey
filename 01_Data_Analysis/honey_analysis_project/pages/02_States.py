import streamlit as st
import pandas as pd
from src.data_processor import load_honey_data

# 1. Page Config & Title
st.set_page_config(page_title="State Analysis", layout="wide")
st.title("📍 State-Specific Insights")

# 2. Load Data
df = load_honey_data()

# 3. Sidebar Selection
state_list = sorted(df['state'].unique())
selected_state = st.sidebar.selectbox('Select a State', state_list)

# 4. Filter Data
# We keep 'year' so the data has a timeline
state_df = df[df['state'] == selected_state].sort_values('year')

# 5. Summary Metrics for the State
st.subheader(f"Statistics for {selected_state}")
col1, col2, col3 = st.columns(3)

avg_stocks = state_df['stocks'].mean()
max_stocks = state_df['stocks'].max()
latest_year = state_df['year'].max()

col1.metric("Avg. Stocks", f"{avg_stocks:,.0f}")
col2.metric("Peak Stocks", f"{max_stocks:,.0f}")
col3.metric("Latest Record", latest_year)

st.divider()

# 6. Visualization vs Raw Data
tab1, tab2 = st.tabs(["📈 Stock Trend", "📄 Raw Data"])

with tab1:
    st.subheader("Inventory Levels Over Time")
    # Streamlit line_chart expects index to be the x-axis for automatic plotting
    chart_data = state_df.set_index('year')[['stocks']]
    st.line_chart(chart_data, color="#FFD700") # Honey Gold color

with tab2:
    st.subheader("Yearly Breakdown")
    # Displaying Year and Stocks clearly
    st.dataframe(state_df[['year', 'stocks', 'production', 'average_price']], use_container_width=True, hide_index=True)