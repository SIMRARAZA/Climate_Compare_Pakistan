
import os
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# Online deployment ke liye API_URL
if not os.getenv("API_URL"):
    try:
        os.environ["API_URL"] = st.secrets["API_URL"]
    except Exception:
        pass

from weather_api import WeatherAPI
from storage import WeatherStorage


st.set_page_config(
    page_title="ClimateCompare Pakistan",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ ClimateCompare Pakistan")

st.subheader("Multi-City Weather Analysis System")

st.write(
    "Compare live weather conditions of major cities of Pakistan."
)


@st.cache_data(ttl=600)
def fetch_weather():

    api = WeatherAPI()

    return api.get_weather()


def get_weather_data():

    try:
        with st.spinner("Fetching live weather data..."):
            return fetch_weather()

    except Exception as error:
        st.error(f"Weather API Error: {error}")
        return None, None


if "weather_current" not in st.session_state:

    current, forecast = get_weather_data()

    if current is not None:
        st.session_state.weather_current = current
        st.session_state.weather_forecast = forecast


# Refresh button
if st.button("Refresh Weather"):

    fetch_weather.clear()

    current, forecast = get_weather_data()

    if current is not None:
        st.session_state.weather_current = current
        st.session_state.weather_forecast = forecast
        st.session_state.saved_current_data = False


if "weather_current" not in st.session_state:

    st.warning("Weather data is not available.")
    st.stop()


# Convert data into DataFrames
df = pd.DataFrame(
    st.session_state.weather_current
)

forecast_df = pd.DataFrame(
    st.session_state.weather_forecast
)


# Save data into SQLite
if not st.session_state.get("saved_current_data", False):

    try:

        storage = WeatherStorage()

        storage.save(df)

        st.session_state.saved_current_data = True

    except Exception as error:

        st.warning(f"Database Error: {error}")


st.header("Current Weather Overview")


# EDA calculations
average = df["Temperature"].mean()

warmest = df.loc[
    df["Temperature"].idxmax(), "City"
]

coolest = df.loc[
    df["Temperature"].idxmin(), "City"
]


# Display statistics
col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Temperature",
    f"{average:.1f} °C"
)

col2.metric(
    "Warmest City",
    warmest
)

col3.metric(
    "Coolest City",
    coolest
)


# Current weather table
st.header("Weather Data by City")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# Temperature graph
st.header("Temperature Comparison")

chart_df = df.set_index("City")

st.bar_chart(
    chart_df,
    y="Temperature"
)


# Forecast section
st.header("Seven-Day Weather Forecast")

if not forecast_df.empty:

    selected_city = st.selectbox(
        "Select a Pakistani City",
        sorted(forecast_df["City"].unique())
    )

    city_data = forecast_df[
        forecast_df["City"] == selected_city
    ]

    st.dataframe(
        city_data,
        use_container_width=True,
        hide_index=True
    )

    forecast_chart = city_data.set_index("Date")[
        ["Max Temperature", "Min Temperature"]
    ]

    st.line_chart(forecast_chart)

else:

    st.info("Forecast data is not available.")


st.header("Data Storage")

st.write(
    "Weather data is stored in CSV files "
    "and SQLite database."
)

st.success("ClimateCompare Pakistan Dashboard Loaded!")

st.caption(
    "Data Source: Open-Meteo API"
)
