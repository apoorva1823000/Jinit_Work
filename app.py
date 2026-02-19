import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lat-Long-Azimuth to Google Maps", layout="wide")

st.title("📍 Lat-Long-Azimuth → Google Maps Links")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel file",
    type=["csv", "xls", "xlsx"]
)

if uploaded_file:
    # Read file based on extension
    try:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
    except Exception as e:
        st.error(f"Failed to read file: {e}")
        st.stop()

    st.subheader("Preview of uploaded data")
    st.dataframe(df.head())

    column = st.selectbox(
        "Select the Lat-Long-Azimuth column",
        df.columns
    )

    if st.button("Generate Google Maps Links"):
        try:
            # Split lat lon azimuth
            parts = (
                df[column]
                .astype(str)
                .str.strip()
                .str.split(r"\s+", expand=True)
            )

            if parts.shape[1] < 2:
                st.error("Column must contain at least Latitude and Longitude.")
                st.stop()

            df["latitude"] = parts[0].astype(float)
            df["longitude"] = parts[1].astype(float)

            if parts.shape[1] >= 3:
                df["azimuth"] = parts[2].astype(float)

            df["google_maps_link"] = (
                "https://www.google.com/maps?q="
                + df["latitude"].astype(str)
                + ","
                + df["longitude"].astype(str)
            )

            st.subheader("Results")
            st.dataframe(df)

            output = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                "⬇️ Download CSV with Google Maps Links",
                data=output,
                file_name="google_maps_links.csv",
                mime="text/csv"
            )

        except Exception as e:
            st.error(f"Error processing data: {e}")
else:
    st.info("Upload a CSV, XLS, or XLSX file to begin.")
