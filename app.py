
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Electronics Sales Dashboard",
                   layout="wide")

st.title("Electronics Sales Dashboard")

df = pd.read_excel("xlsx (1).xlsx")

st.subheader("Sales Data")
st.dataframe(df)

st.subheader("Statistics")
st.write(df.describe())

numeric = df.select_dtypes(include="number")

if not numeric.empty:
    st.subheader("Sales Charts")
    st.bar_chart(numeric)

st.success("Dashboard loaded successfully!")
