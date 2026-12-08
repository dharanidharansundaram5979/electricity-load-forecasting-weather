# Electricity Load Forecasting with Weather Data

Next-hour electricity demand forecasting using historical 5-minute load data resampled to hourly intervals, combined with meteorological features, calendar indicators, and lag/rolling load statistics. Includes an interactive Streamlit web app for inference.

## Overview

- **Notebook**: [`Electricity_Load_Forecasting_Weather_Colab.ipynb`](Electricity_Load_Forecasting_Weather_Colab.ipynb)
- **Web App**: [`app.py`](app.py) (Streamlit demo app using the trained `best_model.pkl` and `features.pkl`)
- **Target**: `target_next_hour` — next-hour average electricity demand (kW)

## Dataset & Preprocessing

- **Raw input**: `powerdemand_5min_2021_to_2024_with weather.csv` (5-minute power demand and weather records)
- **Resampling**: Aggregated from 5-minute intervals to 1-hour means (`1h`), yielding 33,037 hourly modeling rows (`2021-01-02` to `2024-12-11`) after lag/rolling feature engineering and missing-value removal.
- **Train / Test Split** (chronological 80/20 split):
  - **Train**: 26,429 rows (`2021-01-02 00:00:00` to `2024-02-29 08:00:00`)
  - **Test**: 6,608 rows (`2024-02-29 09:00:00` to `2024-12-11 22:00:00`)

## Engineered Features (15 total)

- **Weather**: `temp`, `dwpt`, `rhum`, `wdir`, `wspd`, `pres`
- **Calendar / Time**: `hour`, `day_of_week`, `day`, `month`, `is_weekend`
- **Historical Load (past-only)**: `lag_1`, `lag_24`, `rolling_mean_24`, `rolling_std_24`

## Model Benchmark

Evaluated on the chronological test set:

| Model | MAE | RMSE | R² |
| --- | ---: | ---: | ---: |
| **Random Forest** | **190.02** | **345.53** | **0.9373** |
| XGBoost | 192.75 | 346.16 | 0.9370 |
| Extra Trees | 188.14 | 347.53 | 0.9365 |
| Gradient Boosting | 254.05 | 420.41 | 0.9071 |
| Linear Regression | 375.38 | 527.80 | 0.8536 |

**Best Model**: `Random Forest` (selected by lowest RMSE: `345.53`, `R² = 0.9373`).  
Top feature importances: `lag_1` (0.821), `hour` (0.097), `rolling_mean_24` (0.016), `day` (0.016), `rolling_std_24` (0.015), `temp` (0.010).

## Running Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open and run `Electricity_Load_Forecasting_Weather_Colab.ipynb` with the CSV dataset (`powerdemand_5min_2021_to_2024_with weather.csv`) to generate `best_model.pkl` and `features.pkl` in the project directory.
3. Launch the Streamlit app:
   ```bash
   streamlit run app.py
   ```
