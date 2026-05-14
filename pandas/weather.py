"""Using pandas to read CSV files and perform data analysis on weather data."""
import pandas as pd


# Read the CSV file into a DataFrame
df = pd.read_csv("weather_data.csv")
# Convert the "temp" column to a list
temp_list = df["temp"].to_list()
# Calculate the average temperature
average_temp = sum(temp_list)/len(temp_list)
# Calculate the average temperature using the built-in mean function
mean_temp = df["temp"].mean()
# Get the row where the temperature is the maximum
max_temp_row = df[df.temp == df.temp.max()]
print(f"{max_temp_row= }")
# Calculate the maximum temperature
max_temp = df["temp"].max()
print(f"{max_temp= }")
# Get the row where the day is "Monday"
monday_data = df[df.day == "Monday"]

print("----")

# Convert the temperature to Fahrenheit
day_data = df[df.day == "Monday"].temp.item()
fahrenheit = (day_data * 1.8) + 32
# another way
fahrenheit_2 = df[df.day == "Monday"].temp * 1.8 + 32
print(fahrenheit, "OR", fahrenheit_2)


