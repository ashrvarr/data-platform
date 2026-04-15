import streamlit as st
import requests
import pandas as pd

API_URL = "http://backend:8000"

st.set_page_config(page_title="Smart Data Platform", layout="wide")

st.title("Data Platform")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Products",
    "Category Summary",
    "Price Bands",
    "Pipeline Runs",
    "Assistant"
])

with tab1:
    st.subheader("Products")
    try:
        response = requests.get(f"{API_URL}/products", params={"limit": 20}, timeout=30)
        response.raise_for_status()
        data = response.json()
        st.dataframe(pd.DataFrame(data), use_container_width=True)
    except Exception as e:
        st.error(f"Failed to load products: {e}")

with tab2:
    st.subheader("Category Summary")
    try:
        response = requests.get(f"{API_URL}/analytics/category-summary", timeout=30)
        response.raise_for_status()
        data = response.json()
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)
        if not df.empty:
            st.bar_chart(df.set_index("category")["total_products"])
    except Exception as e:
        st.error(f"Failed to load category summary: {e}")

with tab3:
    st.subheader("Price Band Summary")
    try:
        response = requests.get(f"{API_URL}/analytics/price-band-summary", timeout=30)
        response.raise_for_status()
        data = response.json()
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)
        if not df.empty:
            st.bar_chart(df.set_index("price_band")["total_products"])
    except Exception as e:
        st.error(f"Failed to load price band summary: {e}")

with tab4:
    st.subheader("Pipeline Runs")
    try:
        response = requests.get(f"{API_URL}/analytics/pipeline-runs", timeout=30)
        response.raise_for_status()
        data = response.json()
        st.dataframe(pd.DataFrame(data), use_container_width=True)
    except Exception as e:
        st.error(f"Failed to load pipeline runs: {e}")

with tab5:
    st.subheader("Ask the Assistant")
    question = st.text_input("Ask a question about your data")
    if st.button("Ask"):
        if question.strip():
            try:
                response = requests.post(
                    f"{API_URL}/assistant/ask",
                    json={"question": question},
                    timeout=30
                )
                response.raise_for_status()
                result = response.json()
                st.success(result["answer"])
            except Exception as e:
                st.error(f"Assistant request failed: {e}")
        else:
            st.warning("Please enter a question.")