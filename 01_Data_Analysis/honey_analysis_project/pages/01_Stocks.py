import streamlit as st
import pandas as pd
from src.data_processor import load_honey_data

# 1. Setup
st.set_page_config(page_title="Top Production", layout="wide")
st.title("🏆 Production Leaders")

# 2. Load cached data
df = load_honey_data()

# 3. Aggregation Logic
# Note: Added .sort_values() to ensure the 'head' actually gives us the HIGHEST producers
top_10_df = (
    df.groupby('state')['production']
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

# 4. UI Layout
col1, col2 = st.columns([1, 1.5]) # Giving more space to the chart

with col1:
    st.subheader("Data Summary")
    # Using st.dataframe looks much cleaner than st.code
    st.dataframe(
        top_10_df, 
        column_config={
            "state": "State Name",
            "production": st.column_config.NumberColumn("Total Production", format="%d lbs")
        },
        hide_index=True,
        use_container_width=True
    )

with col2:
    st.subheader("Visual Comparison")
    # A bar chart is the standard way to compare categories
    st.bar_chart(
        data=top_10_df, 
        x="state", 
        y="production", 
        color="#f39c12" # Honey Orange
    )

# 5. Adding "Insight" (The 'Senior' touch)
top_state = top_10_df.iloc[0]['state']
total_top_10 = top_10_df['production'].sum()
st.info(f"**Insight:** {top_state} is the leading producer. These top 10 states combined produce {total_top_10:,.0f} lbs of honey.")