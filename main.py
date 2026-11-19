
from weather_api import WeatherAPI
from analyzer import WeatherAnalyzer
from storage import WeatherStorage


def main():

    try:

        # EXTRACT
        api = WeatherAPI()

        print("Fetching weather data...")

        current_data, forecast_data = api.get_weather()

        print("Weather data fetched successfully!")

        # TRANSFORM AND EDA
        analyzer = WeatherAnalyzer(
            current_data,
            forecast_data
        )

        analyzer.show_analysis()

        # LOAD INTO CSV
        analyzer.save_csv()

        # CREATE GRAPHS
        analyzer.create_graphs()

        # LOAD INTO DATABASE
        storage = WeatherStorage()

        storage.save(analyzer.df)

        history = storage.load_history()

        history.to_csv(
            "output/weather_history.csv",
            index=False
        )

        print("\n===== PREVIOUS WEATHER HISTORY =====")

        print(history.tail(16).to_string(index=False))

        print("\nETL PIPELINE COMPLETED SUCCESSFULLY!")

    except Exception as error:

        print("Error:", error)


if __name__ == "__main__":
    main()
