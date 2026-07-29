import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Data Cleaning App")

uploaded = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded is not None:
    df = pd.read_csv(uploaded)
    st.write("Original Data:", df.head())

    if st.button("Clean Data"):
        # Missing values fill
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].fillna('Unknown')
        for col in df.select_dtypes(include=['int64', 'float64']).columns:
            df[col] = df[col].fillna(df[col].median())
        df = df.drop_duplicates()

        st.success("Data cleaned!")
        st.write("Cleaned Data:", df.head())

        fig, ax = plt.subplots()
        sns.countplot(x='depression', data=df)
        st.pyplot(fig)

        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download Clean CSV", csv, "clean.csv", "text/csv")