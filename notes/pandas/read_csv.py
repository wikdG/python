"""This script reads a CSV file containing data, extracts the data, counts the occurrences of each data,
and saves the results to a new CSV file."""

import pandas as pd


# Read the CSV file into a DataFrame
df = pd.read_csv("_.csv")
info = pd.DataFrame(df["column"])
#info.value_counts().to_csv("new_.csv")
