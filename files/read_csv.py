"""Read CSV file using the csv module and extract temperatures."""
import csv


# csv module.
# Read CSV file, extracts the temperatures
with open("../pandas/weather_data.csv") as f:
   data = csv.reader(f)
   temperatures = []
   for row in data:
       if row[1] != "temp":
           temperatures.append(int(row[1]))
   print(temperatures)