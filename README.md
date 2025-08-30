# COVID-19 Data Dashboard 🌍

This is an interactive COVID-19 Data Dashboard built using **Python** and **Streamlit**. It fetches real-time COVID-19 statistics from public REST APIs and allows users to visualize and explore global and country-specific data.

---

## Features

* Fetch live COVID-19 data from:

  * [COVID19API](https://covid19api.com/) (if available)
  * [disease.sh](https://disease.sh/) (fallback, reliable)
* Display top N countries by **Total Confirmed**, **Total Deaths**, or **Total Recovered**
* Search for any country's COVID-19 statistics with fuzzy matching (e.g., "Malayasia" → "Malaysia")
* Interactive visualizations using **matplotlib**
* Easy to extend for additional metrics or data sources

---

## Technologies Used

* Python 3
* Streamlit (web app framework)
* Requests (API requests)
* Pandas (data manipulation)
* Matplotlib (data visualization)

---

## Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
```

2. Navigate into the project folder:

```bash
cd covid_dashboard
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the Streamlit app locally:

```bash
streamlit run app.py
```

Open the provided URL in your browser to explore the dashboard.

---

## Deployment

You can deploy this app online using **Streamlit Community Cloud**:

1. Push your repository to GitHub.
2. Go to [Streamlit Cloud](https://share.streamlit.io/) and log in with GitHub.
3. Click **New App**, select your repo and branch, and set `app.py` as the entry point.
4. Your dashboard will be live at a public URL.

---

## License

This project is open-source and available for educational and portfolio purposes.

