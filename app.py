import streamlit as st
from parser import normalize_bank_csv

st.title("🧾 Bank Statement Analyzer")

uploaded_file = st.file_uploader("Upload your bank statement CSV", type="csv")

if uploaded_file is not None:
    data = normalize_bank_csv(uploaded_file)
    st.subheader("Normalized Transactions")
    st.dataframe(data)
