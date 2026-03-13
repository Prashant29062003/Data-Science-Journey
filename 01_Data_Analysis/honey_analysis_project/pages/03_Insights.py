import streamlit as st
import matplotlib.pyplot as plt
from src.data_processor import load_honey_data

df = load_honey_data()

state_choice = st.sidebar.selectbox("Select State for Trend", df['state'].unique())
state_data = df[df['state'] == state_choice]

fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(state_data['year'], state_data['stocks'], color='gold')
ax.set_title(f'Honey Stocks Trend: {state_choice}')
ax.set_xlabel('Year')
ax.set_ylabel('Stock Volume')

st.pyplot(fig)