import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

st.title("🌍 COVID-19 Data Dashboard")
st.write("Real-time COVID-19 statistics using REST API")

# Fetch data with retries
@st.cache_data
def fetch_covid_data():
    url = "https://api.covid19api.com/summary"
    session = requests.Session()
    retries = Retry(total=5, backoff_factor=1)
    session.mount('https://', HTTPAdapter(max_retries=retries))
    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching data: {e}")
        return None

data = fetch_covid_data()

if data:
    # Process data
    countries = data['Countries']
    df = pd.DataFrame([(c['Country'], c['TotalConfirmed'], c['TotalDeaths'], c['TotalRecovered']) 
                       for c in countries],
                      columns=['Country', 'TotalConfirmed', 'TotalDeaths', 'TotalRecovered'])
    
    # Top N countries plot
    top_n = st.slider("Select number of top countries to display:", 5, 20, 10)
    column = st.selectbox("Select metric to visualize:", ['TotalConfirmed', 'TotalDeaths', 'TotalRecovered'])
    df_sorted = df.sort_values(by=column, ascending=False).head(top_n)
    
    st.subheader(f"Top {top_n} Countries by {column}")
    fig, ax = plt.subplots(figsize=(10,6))
    ax.barh(df_sorted['Country'], df_sorted[column], color='skyblue')
    ax.invert_yaxis()
    st.pyplot(fig)
    
    # Country search
    country_name = st.text_input("Search for a country:")
    if country_name:
        country = df[df['Country'].str.lower() == country_name.lower()]
        if not country.empty:
            st.write(country)
        else:
            st.warning("Country not found.")
else:
    st.info("Data is not available. Please check your internet connection or try again later.")

