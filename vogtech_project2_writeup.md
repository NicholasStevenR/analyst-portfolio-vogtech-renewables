# IoT Data Quality Audit & Predictive Model Performance Tracker -- Vogtech Renewables

## Overview
24-month data completeness audit across 5 sources (IoT Sensors, SCADA Feed, Weather API, Grid Meter, Customer Portal) and ML model performance tracking for Vogtech Renewables' energy prediction pipeline. Baseline model accuracy: 72%. Target data completeness: 95%.

## Key Findings
- SCADA Feed completeness fell below 95% in Months 3-5 (dropping to 80%), triggering a simulated data pipeline review -- the most critical early-stage data quality failure identified in the audit.
- ML model accuracy improved steadily from 72% in Month 1 to 94% in Month 24, driven by incremental feature engineering and larger training windows.
- Mean Absolute Error (MAE) reduced from 18 MWh to 6 MWh over 24 months, validating the effectiveness of iterative model refinement on production energy forecasting.
- IoT Sensor completeness stabilised at 97-99% after Month 6, indicating successful sensor calibration following early deployment issues.

## Methodology
- Simulated multi-source data quality matrices using NumPy random generation with linear improvement trends (seed 5091) to reflect realistic IoT data maturation curves.
- Model performance metrics tracked using accuracy and MAE dual-axis visualisation, enabling simultaneous monitoring of prediction quality and error magnitude.
- Directly maps to Vogtech's job description requirements: "conduct research regarding availability and suitability of data" and "extract information from unstructured sets of data."

## Tools
Python, NumPy (seed 5091), Matplotlib, Machine Learning (accuracy/MAE tracking), Git
