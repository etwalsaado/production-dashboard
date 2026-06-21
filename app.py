import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Production Dashboard")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)

    st.write("Data Preview")

    st.dataframe(data)

successful_products = len(data[data["Status"] == "Success"])

failed_products = len(data[data["Status"] == "Failed"])

average_time = data["Production_Time"].mean()

st.write("### Production Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Successful", successful_products)

col2.metric("Failed", failed_products)

col3.metric("Avg Time", f"{average_time:.2f} min")


status_counts = data["Status"].value_counts()

fig, ax = plt.subplots()

status_counts.plot(kind="bar", ax=ax)

st.pyplot(fig)