"""Generate a DataFrame from a dictionary."""

import pandas as pd

scratch_data = {
    "cars": ["BMW", "Audi", "Toyota"],
    "models": ["X5", "A4", "Corolla"],
    "prices": [50000, 40000, 30000]
}
# Convert the dictionary to a DataFrame and save it to a CSV file
scratch_data = pd.DataFrame(scratch_data)
#scratch_data.to_csv("scratch_data.csv")