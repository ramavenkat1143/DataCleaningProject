import streamlit as st
import pandas as pd
from data_cleaning import clean_data
import io

st.title("Data Cleaning Utility")

st.write("Upload a CSV file to clean it. The app will remove duplicates, fill missing values, remove outliers (Age > 100), and clean text.")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Original Data:")
    st.dataframe(df)

    if st.button("Clean Data"):
        df_cleaned = clean_data(df)
        st.write("Cleaned Data:")
        st.dataframe(df_cleaned)

        # Download button
        csv = df_cleaned.to_csv(index=False)
        st.download_button(
            label="Download Cleaned CSV",
            data=csv,
            file_name="cleaned_data.csv",
            mime="text/csv"
        )