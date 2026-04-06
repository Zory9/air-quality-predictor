import pandas as pd
import numpy as np

daily_pollution = pd.read_excel("day.xls", sheet_name="pavlovo", header=1, usecols="A:C", 
                                dtype={"O3": float, "RM10": float})

hourly_weather = pd.read_excel("hour.xls", sheet_name="pavlovo", header=1, usecols=[0,2,3,4,6,7], 
                               dtype={"NO": float, "NO2": float, "AirTemp": float, "Press": float, "UMR": float})

combined = pd.DataFrame()
for i in range(daily_pollution["Date"].size):
    current_date = daily_pollution["Date"][i]
    daily_o3 = daily_pollution["O3"][i]
    daily_pm10 = daily_pollution["RM10"][i]

    date_string = str(current_date)[:10]
    matching_hours = hourly_weather[hourly_weather["Date"].astype(str).str.contains(date_string)].copy()

    matching_hours.insert(len(matching_hours.columns), "O3", daily_o3)
    matching_hours.insert(len(matching_hours.columns), "PM10", daily_pm10)
    combined = pd.concat([combined, matching_hours], ignore_index=True)

combined_no_missing = combined.dropna()
combined_rounded = combined_no_missing.round({
    "NO": 2, "NO2": 2, "O3": 2, "PM10": 2, "AirTemp": 1, "UMR": 1, "Press": 0
})

combined_rounded.to_csv("merged.csv", index=False, columns=["NO", "NO2", "AirTemp", "Press", "UMR", "O3", "PM10"])
print("File merged.csv created successfully!")