
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


class WeatherAnalyzer:

    def __init__(self, current_data, forecast_data):
        self.df = pd.DataFrame(current_data)
        self.forecast_df = pd.DataFrame(forecast_data)

    # EDA Analysis
    def show_analysis(self):

        print("\n===== PAKISTAN WEATHER COMPARISON =====")
        print(self.df.to_string(index=False))

        print("\n===== CURRENT WEATHER STATISTICS =====")

        print("Total Cities:", len(self.df))

        average = np.mean(self.df["Temperature"])
        print("Average Temperature:", round(average, 2), "°C")

        warmest = self.df.loc[
            self.df["Temperature"].idxmax(), "City"
        ]

        coolest = self.df.loc[
            self.df["Temperature"].idxmin(), "City"
        ]

        print("Warmest City:", warmest)
        print("Coolest City:", coolest)

        print("\n===== FORECAST ANALYSIS =====")

        if not self.forecast_df.empty:

            avg_max = np.mean(
                self.forecast_df["Max Temperature"]
            )

            avg_min = np.mean(
                self.forecast_df["Min Temperature"]
            )

            print("Average Maximum Temperature:",
                  round(avg_max, 2), "°C")

            print("Average Minimum Temperature:",
                  round(avg_min, 2), "°C")

            highest = self.forecast_df.loc[
                self.forecast_df["Max Temperature"].idxmax()
            ]

            print("Highest Forecast Temperature:",
                  highest["Max Temperature"], "°C")

            print("City:", highest["City"])
            print("Date:", highest["Date"])

    # Save data into CSV files
    def save_csv(self):

        os.makedirs("output", exist_ok=True)

        self.df.to_csv(
            "output/weather_data.csv",
            index=False
        )

        self.forecast_df.to_csv(
            "output/forecast_data.csv",
            index=False
        )

        print("\nWeather CSV files saved successfully!")

    # Create graphs
    def create_graphs(self):

        os.makedirs("output", exist_ok=True)

        # Current temperature graph
        plt.figure(figsize=(11, 6))

        plt.bar(
            self.df["City"],
            self.df["Temperature"]
        )

        plt.title("Current Temperature Comparison")
        plt.xlabel("Cities of Pakistan")
        plt.ylabel("Temperature (°C)")
        plt.xticks(rotation=35)
        plt.tight_layout()

        plt.savefig(
            "output/temperature_comparison.png",
            dpi=150
        )

        plt.close()

        # Forecast temperature graph
        if not self.forecast_df.empty:

            forecast_average = self.forecast_df.groupby(
                "City"
            )[["Max Temperature", "Min Temperature"]].mean()

            forecast_average.plot(
                kind="bar",
                figsize=(11, 6)
            )

            plt.title("Average Forecast Temperature")
            plt.xlabel("Cities of Pakistan")
            plt.ylabel("Temperature (°C)")
            plt.xticks(rotation=35)
            plt.tight_layout()

            plt.savefig(
                "output/forecast_comparison.png",
                dpi=150
            )

            plt.close()

        print("\nWeather graphs saved successfully!")
