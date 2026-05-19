"""Dictionary Comprehension"""

import random
import pandas as pd

# Results
names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]
students_score = {student:random.randint(1,100) for student in names}
print(students_score)
# Who passed with 60+
passed_students = {key:value for (key, value) in students_score.items() if value>=60}
print(passed_students)
# How many words in each word
sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
result = {key:len(key) for key in sentence.split()}

# Convert temperature
weather_c = {"Monday": 12, "Tuesday": [14, 15], "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
weather_f = {day:temp* 9/5 + 32  for (day, temp) in weather_c.items()}
print(weather_c)
weather_c = pd.DataFrame(weather_c)
print(weather_c)
for (index, row) in weather_c.iterrows():
    print(row)
