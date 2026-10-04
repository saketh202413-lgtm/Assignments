# AQI - Finding AQI

## Objective

The objective of this part of the assignment is to implement AQI's algorithm by taking a few atmospheric parameters as input and testing it on a chosen city.

## Dataset

The air-quality data is stored in `aqi_data.csv`.

The dataset contains atmospheric parameters such as PM2.5, PM10, CO, NO2, SO2, and O3 for different cities.

The dataset is used for calculating the Air Quality Index (AQI) for the selected city.

## Implementation

The program performs the following steps:

1. Reads the atmospheric parameter values from the dataset.
2. Takes the required pollutant parameters as input.
3. Calculates the AQI sub-index for each pollutant.
4. Determines the overall AQI value.
5. Classifies the AQI into the corresponding air-quality category.
6. Displays the AQI value and category for the chosen city.

## AQI Categories

| AQI Range | Category |
|---|---|
| 0–50 | Good |
| 51–100 | Satisfactory |
| 101–200 | Moderately Polluted |
| 201–300 | Poor |
| 301–400 | Very Poor |
| 401–500 | Severe |

## Running the Program

From the project root directory, run:

```bash
python src/aqi.py
