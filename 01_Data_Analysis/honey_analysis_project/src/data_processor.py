import pandas as pd
import streamlit as st

@st.cache_data
def load_honey_data():
    # Load CSV
    df = pd.read_csv("./data/US_honey_dataset_updated.csv")
    # Optional: Add cleaning logic here (e.g., date conversion)
    
    # Save as Parquet (run once to convert)
    df.to_parquet("./data/US_honey_dataset_updated.parquet", engine="pyarrow")
    
    return df   