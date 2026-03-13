# US Honey Production Analytics Dashboard

## 📌 Project Overview
A production-grade analysis tool designed to visualize 25 years of US Honey production data. This project solves the problem of "slow data loading" in Streamlit by implementing a cached, optimized data pipeline.

## 🏗️ Architecture
* **Data Layer:** Optimized `.parquet` storage for faster I/O.
* **Logic Layer:** `src/data_processor.py` handles all math and cleaning.
* **UI Layer:** Multi-page Streamlit interface for different user personas (Executive vs. Analyst).

## 💡 Key Technical Implementations
1.  **Singleton Pattern:** Used `@st.cache_data` to ensure the CSV is only read once per session.
2.  **Stateful Filtering:** Dynamic state selection that updates metrics and charts across different pages.
3.  **Vectorized Operations:** Used Pandas `groupby` and `agg` for high-speed statistical calculations.

## 🚦 How to Run
```bash
# From this directory:
uv sync
uv run streamlit run app.py