# IDASM Bootcamp Final Project — Air Quality

**Student:** Abderrahmane Lalaoui  
**Project:** Option B — Air Quality  
**GitHub repository:** https://github.com/chiriko26/idasm-final-air-quality-lalaoui-abderrahmane

## About the project

This project looks at air-quality measurements collected by 120 monitoring stations in 12 Algerian cities. The main focus is PM2.5: very small particles in the air that are measured here in micrograms per cubic metre (µg/m³).

The work follows the project brief: I explored the supplied data, checked its quality, prepared a cleaned dataset, built a baseline linear regression model to estimate PM2.5, and put the main findings into an Excel dashboard. There is also an interactive map showing the station locations.

## What is included

- `data/raw/` — the two original CSV files supplied for the project.
- `data/processed/air_quality_cleaned.csv` — the prepared readings joined with station information.
- `notebooks/air_quality_analysis.ipynb` — the step-by-step analysis, cleaning and modelling work.
- `src/analysis.py` — a Python script for the analysis workflow.
- `dashboard/air_quality_dashboard.xlsx` — the Excel dashboard and supporting sheets.
- `dashboard/station_pollution_map.html` — an interactive map of the 120 stations. An internet connection is needed for its map tiles.
- `report/Final_Report_Abderrahmane_Lalaoui.pdf` — the written project report.
- `figures/` — charts used in the analysis and report.

## Main results

The dataset contains 10,000 readings. The average PM2.5 concentration is 41.91 µg/m³, and 70.65% of readings are above the 35.4 µg/m³ threshold used in the assignment. The highest station average in this dataset is Blida-04 at 48.08 µg/m³.

A baseline linear regression model was evaluated using an 80/20 train-test split (`random_state=42`). Its test results were RMSE 19.15 µg/m³, MAE 5.19 µg/m³ and R² 0.218. This is a modest result: the model captures some patterns, but much of the variation in daily PM2.5 remains unexplained.

## Using the dashboard

The Excel workbook has dropdowns for industrial tier and green-cover band, plus a station selector. The dropdowns update the KPI cards, and the station selector gives a lookup for an individual station. The comparison charts and top-ten ranking stay on the full dataset rather than changing with those dropdowns. The green-cover scatter chart is zoomed to 0–100 µg/m³ so the main cloud is easier to read; the report includes a full-range plot, and the 50 readings above 100 remain in the cleaned data.

## Notes on the analysis

Missing values in NO2, humidity and green cover were filled using the median. Potential outliers were reviewed using the IQR rule; plausible extreme readings were retained rather than removed automatically. `station_id` was not used as a model predictor because it identifies a station rather than measuring an environmental condition.

The findings describe patterns in the supplied dataset. They should not be read as proof that one factor causes another, and the regression is intended as a baseline rather than an operational forecasting tool.

---

Prepared for the IDASM Bootcamp final project.

## Running the project

Use Python 3.10 or newer. In VS Code, open the main project folder, then open **Terminal → New Terminal**.

On Windows, create and activate a small virtual environment:

```powershell
py -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

In VS Code, select `.venv` as the Python interpreter. Open the notebook and select the same `.venv` under **Select Kernel**. Then open `notebooks/air_quality_analysis.ipynb` and choose **Run All**.

To run the separate script from the project folder:

```powershell
python src/analysis.py
```

If Python reports `No module named 'matplotlib'` or `No module named 'sklearn'`, the packages are missing from the selected environment. Activate `.venv`, run the install command above, and select `.venv` as the notebook kernel. These messages usually mean the environment needs setup; they do not by themselves mean the analysis code is wrong.

