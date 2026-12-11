# with open("weather_data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)

# import csv

# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperature = []
#     for i, row in enumerate(data):
#         print(row)
#         if i > 0:
#             temperature.append(int(row[1]))
#     print(temperature)


import pandas as pd

data = pd.read_csv("weather_data.csv")
# print(type(data["temp"]))

# to get hold of the column:
# temperature_col = data["temp"]

# to convert the series into a list:
# temp_list = data["temp"].to_list()
# print(temp_list)

# avg_temperature = data["temp"].mean()
# max_temperature = data["temp"].max()
# print("the average temperature is: ", avg_temperature)
# print("the max temperature is: ", max_temperature)

# to get hold of the row
print(data[data["day"] == "Monday"])
print(data[data["temp"] == data["temp"].max()])

monday = data[data["day"] == "Monday"]
print(monday["temp"])


# How to create a dataframe from scratch:
data_dict = {
    "PhD students": ["Simone", "Aya"],
    "scorse": [100, 100]
}
data = pd.DataFrame(data_dict)
print(data)
data.to_csv("new_data.csv")

data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
print(data)
