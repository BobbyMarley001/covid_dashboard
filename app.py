import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests
import difflib
import sys

st.set_page_config(page_title="COVID-19 Data Dashboard", layout="wide")

st.title("🌍 COVID-19 Data Dashboard")
st.write("Real-time COVID-19 statistics using REST API (with fallback support)")

# ---------------------------
# Fetch Data Function
# ---------------------------
@st.cache_data
def fetch_covid_data():
    # Try primary API (covid19api.com)
    url_primary = "https://api.covid19api.com/summary"
    try:
        response = requests.get(url_primary, timeout=10)
        response.raise_for_status()
        data = response.json()
        if "Countries" in data:
            st.success("✅ Data loaded from covid19api.com")
            return data
    except Exception as e:
        # Print error only in console, not in UI
        print(f"[DEBUG] Primary API failed: {e}", file=sys.stderr)

    # Fallback API (disease.sh)
    url_fallback = "https://disease.sh/v3/covid-19/countries"
    try:
        response = requests.get(url_fallback, timeout=10)
        response.raise_for_status()
        countries = response.json()
        # Normalize into same format
        data = {
            "Countries": [
                {
                    "Country": c["country"],
                    "TotalConfirmed": c["cases"],
                    "TotalDeaths": c["deaths"],
                    "TotalRecovered": c.get("recovered", 0),
                }
                for c in countries
            ]
        }
        st.success("✅ Data loaded from disease.sh (fallback)")
        return data
    except Exception as e:
        st.error(f"❌ Could not fetch data from any API: {e}")
        return None


# ---------------------------
# Main Logic
# ---------------------------
data = fetch_covid_data()

if data:
    countries = data["Countries"]
    df = pd.DataFrame(
        [(c["Country"], c["TotalConfirmed"], c["TotalDeaths"], c["TotalRecovered"])
         for c in countries],
        columns=["Country", "TotalConfirmed", "TotalDeaths", "TotalRecovered"]
    )

    # Clean numeric columns
    df = df.fillna(0)
    df["TotalConfirmed"] = df["TotalConfirmed"].astype(int)
    df["TotalDeaths"] = df["TotalDeaths"].astype(int)
    df["TotalRecovered"] = df["TotalRecovered"].astype(int)

    # Sidebar controls
    st.sidebar.header("Settings")
    top_n = st.sidebar.slider("Select number of top countries:", 5, 20, 10)
    column = st.sidebar.selectbox("Select metric:", 
                                  ["TotalConfirmed", "TotalDeaths", "TotalRecovered"])

    # Top N plot
    df_sorted = df.sort_values(by=column, ascending=False).head(top_n)
    st.subheader(f"Top {top_n} Countries by {column}")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(df_sorted["Country"], df_sorted[column], color="skyblue")
    ax.invert_yaxis()
    st.pyplot(fig)

    # Search
    st.subheader("🔍 Search for a Country")
    country_name = st.text_input("Enter country name:")
    if country_name:
        matches = df[df["Country"].str.lower().str.contains(country_name.lower())]
        if not matches.empty:
            st.write(matches)
        else:
            close = difflib.get_close_matches(country_name, df["Country"].tolist(), n=1)
            if close:
                st.info(f"Did you mean: **{close[0]}**?")
                st.write(df[df["Country"] == close[0]])
            else:
                st.warning("Country not found.")

else:
    st.info("Data is not available. Please check your internet connection or try again later.")

