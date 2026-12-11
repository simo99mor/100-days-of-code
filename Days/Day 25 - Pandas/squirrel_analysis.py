import pandas as pd

data = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

gray_squirrel_count = len(data[data["Primary Fur Color"] == "Gray"])
black_squirrel_count = len(data[data["Primary Fur Color"] == "Black"])
cinnamon_squirrel_count = len(data[data["Primary Fur Color"] == "Cinnamon"])

print(f"{gray_squirrel_count}, {black_squirrel_count}, {cinnamon_squirrel_count}")

data_summary_dict = {
    "Fur color": ["Gray", "Black", "Cinnamon"],
    "Count": [gray_squirrel_count,black_squirrel_count,cinnamon_squirrel_count]
}

print(data_summary_dict)
data_summary = pd.DataFrame(data_summary_dict)
data_summary.to_csv("data_summary.csv")