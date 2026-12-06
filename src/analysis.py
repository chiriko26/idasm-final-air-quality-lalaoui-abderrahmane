"""Air quality analysis for the IDASM final project.

Run this file from the project folder with:
    python src/analysis.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
readings = pd.read_csv(ROOT / "data" / "raw" / "environment_air_quality.csv")
stations = pd.read_csv(ROOT / "data" / "raw" / "stations.csv")

target = "pm25_ugm3"
features = [
    column for column in readings.select_dtypes(include="number").columns
    if column not in ["station_id", target]
]

# Fill missing predictor values with each column's median.
cleaned = readings.copy()
for column in features:
    cleaned[column] = cleaned[column].fillna(cleaned[column].median())

# Add station names and locations to the cleaned readings.
cleaned = cleaned.merge(stations, on="station_id", how="left", validate="many_to_one")
output_folder = ROOT / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)
cleaned.to_csv(output_folder / "air_quality_cleaned.csv", index=False)

# Split the data and train a basic linear regression model.
X_train, X_test, y_train, y_test = train_test_split(
    readings[features], readings[target], test_size=0.20, random_state=42
)
model = Pipeline([
    ("fill_missing", SimpleImputer(strategy="median")),
    ("regression", LinearRegression()),
])
model.fit(X_train, y_train)
predictions = model.predict(X_test)

print(f"RMSE: {np.sqrt(mean_squared_error(y_test, predictions)):.2f}")
print(f"MAE:  {mean_absolute_error(y_test, predictions):.2f}")
print(f"R²:   {r2_score(y_test, predictions):.3f}")
