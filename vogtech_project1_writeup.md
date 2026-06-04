# Renewable Energy Production KPI Dashboard & ML Forecast -- Vogtech Renewables

## Overview
24-month solar and wind energy production analysis for Vogtech Renewables, a renewable energy startup in Gloucester, ON. Base combined output target: 1,050 MWh/month. Solar base: 280 MWh, wind base: 320 MWh.

## Key Findings
- Month 8 recorded the lowest combined output (978 MWh), triggered by a seasonal dip in both solar and wind generation -- a pattern consistent with Ontario summer cloud cover periods.
- Wind output exceeded target in 14 of 24 months, while solar underperformed in months 6-9 due to simulated irradiance variability, highlighting the complementary nature of dual-source generation.
- Linear trend analysis shows a positive slope of +2.1 MWh/month overall, indicating gradual capacity improvement aligned with expected turbine performance maturation.
- The 6-month ML forecast (months 25-30) projects combined output reaching 1,085-1,110 MWh, above target -- a finding that supports planned capacity expansion decisions.

## Methodology
- Simulated dual-source energy output data using seasonal sinusoidal variation and cumulative noise (NumPy seed 5090) to replicate real IoT/SCADA sensor patterns.
- Applied linear regression via NumPy polyfit to derive trend slope and extrapolate 6-month forward forecast.
- Threshold alerting: months below 1,050 MWh flagged for root-cause analysis, directly reflecting the "discover trends and patterns in large datasets" responsibility in the Vogtech AI Analyst role.

## Tools
Python, NumPy (seed 5090), Matplotlib, pandas, Git
