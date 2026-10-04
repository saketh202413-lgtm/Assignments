
import requests
from datetime import datetime, timedelta


# ============================================================
# 1. AQI CATEGORIES - INDIA
# ============================================================

def get_aqi_category(aqi):

    if aqi <= 50:
        return "Good", "Air quality is good."

    elif aqi <= 100:
        return "Satisfactory", "Air quality is satisfactory."

    elif aqi <= 200:
        return "Moderate", "Sensitive people may experience discomfort."

    elif aqi <= 300:
        return "Poor", "People with respiratory problems may be affected."

    elif aqi <= 400:
        return "Very Poor", "Health effects may occur with prolonged exposure."

    else:
        return "Severe", "Health alert. Avoid prolonged outdoor exposure."


# ============================================================
# 2. INDIAN AQI BREAKPOINTS
# ============================================================

# PM2.5 breakpoints
PM25_BREAKPOINTS = [
    (0, 30, 0, 50),
    (31, 60, 51, 100),
    (61, 90, 101, 200),
    (91, 120, 201, 300),
    (121, 250, 301, 400),
    (251, 500, 401, 500)
]

# PM10 breakpoints
PM10_BREAKPOINTS = [
    (0, 50, 0, 50),
    (51, 100, 51, 100),
    (101, 250, 101, 200),
    (251, 350, 201, 300),
    (351, 430, 301, 400),
    (431, 600, 401, 500)
]


# ============================================================
# 3. CALCULATE SUB-INDEX
# ============================================================

def calculate_sub_index(concentration, breakpoints):

    for bp_low, bp_high, aqi_low, aqi_high in breakpoints:

        if bp_low <= concentration <= bp_high:

            sub_index = (
                ((aqi_high - aqi_low) /
                 (bp_high - bp_low))
                * (concentration - bp_low)
                + aqi_low
            )

            return round(sub_index)

    # If concentration is higher than the highest breakpoint
    return 500


# ============================================================
# 4. CALCULATE AQI
# ============================================================

def calculate_aqi(pm25, pm10):

    pm25_aqi = calculate_sub_index(
        pm25,
        PM25_BREAKPOINTS
    )

    pm10_aqi = calculate_sub_index(
        pm10,
        PM10_BREAKPOINTS
    )

    # Highest pollutant sub-index becomes AQI
    aqi = max(pm25_aqi, pm10_aqi)

    if pm25_aqi > pm10_aqi:
        dominant_pollutant = "PM2.5"

    elif pm10_aqi > pm25_aqi:
        dominant_pollutant = "PM10"

    else:
        dominant_pollutant = "PM2.5 and PM10"

    return aqi, dominant_pollutant, pm25_aqi, pm10_aqi


# ============================================================
# 5. FIND CITY COORDINATES
# ============================================================

def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(url, params=params)

    data = response.json()

    if "results" not in data or len(data["results"]) == 0:
        print("City not found.")
        return None

    location = data["results"][0]

    return (
        location["latitude"],
        location["longitude"],
        location["name"],
        location.get("country", "")
    )


# ============================================================
# 6. GET AIR QUALITY DATA
# ============================================================

def get_air_quality(latitude, longitude):

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,

        # Current pollutant concentrations
        "current": "pm2_5,pm10",

        # Hourly forecast
        "hourly": "pm2_5,pm10",

        # Forecast for today + tomorrow
        "forecast_days": 2,

        # Local time
        "timezone": "auto"
    }

    response = requests.get(url, params=params)

    return response.json()


# ============================================================
# 7. FIND TOMORROW'S DATA
# ============================================================

def get_tomorrow_average(data):

    hourly = data["hourly"]

    times = hourly["time"]
    pm25_values = hourly["pm2_5"]
    pm10_values = hourly["pm10"]

    tomorrow = (
        datetime.now().date()
        + timedelta(days=1)
    )

    tomorrow_pm25 = []
    tomorrow_pm10 = []

    for i in range(len(times)):

        time_string = times[i]

        date_string = time_string.split("T")[0]

        date = datetime.strptime(
            date_string,
            "%Y-%m-%d"
        ).date()

        if date == tomorrow:

            if pm25_values[i] is not None:
                tomorrow_pm25.append(
                    pm25_values[i]
                )

            if pm10_values[i] is not None:
                tomorrow_pm10.append(
                    pm10_values[i]
                )

    if len(tomorrow_pm25) == 0:
        return None, None

    avg_pm25 = sum(tomorrow_pm25) / len(tomorrow_pm25)
    avg_pm10 = sum(tomorrow_pm10) / len(tomorrow_pm10)

    return avg_pm25, avg_pm10


# ============================================================
# 8. MAIN PROGRAM
# ============================================================

def main():

    print("=" * 60)
    print("        AIR QUALITY INDEX MONITORING SYSTEM")
    print("=" * 60)

    city = input("\nEnter city name: ")

    # --------------------------------------------------------
    # Find coordinates
    # --------------------------------------------------------

    coordinates = get_coordinates(city)

    if coordinates is None:
        return

    latitude, longitude, city_name, country = coordinates

    print("\nLocation:")
    print(city_name, ",", country)

    print("Latitude :", latitude)
    print("Longitude:", longitude)

    # --------------------------------------------------------
    # Get air quality
    # --------------------------------------------------------

    data = get_air_quality(
        latitude,
        longitude
    )

    # --------------------------------------------------------
    # CURRENT AQI
    # --------------------------------------------------------

    current = data["current"]

    current_pm25 = current["pm2_5"]
    current_pm10 = current["pm10"]

    current_aqi, current_dominant, current_pm25_index, current_pm10_index = calculate_aqi(
        current_pm25,
        current_pm10
    )

    current_category, current_message = get_aqi_category(
        current_aqi
    )

    # --------------------------------------------------------
    # TOMORROW AQI
    # --------------------------------------------------------

    tomorrow_pm25, tomorrow_pm10 = get_tomorrow_average(data)

    if tomorrow_pm25 is not None:

        tomorrow_aqi, tomorrow_dominant, tomorrow_pm25_index, tomorrow_pm10_index = calculate_aqi(
            tomorrow_pm25,
            tomorrow_pm10
        )

        tomorrow_category, tomorrow_message = get_aqi_category(
            tomorrow_aqi
        )

    # --------------------------------------------------------
    # DISPLAY CURRENT AQI
    # --------------------------------------------------------

    print("\n" + "=" * 60)
    print("                CURRENT AIR QUALITY")
    print("=" * 60)

    print(f"PM2.5 concentration : {current_pm25:.2f} µg/m³")
    print(f"PM10 concentration  : {current_pm10:.2f} µg/m³")

    print(f"\nPM2.5 Sub-index     : {current_pm25_index}")
    print(f"PM10 Sub-index      : {current_pm10_index}")

    print(f"\nCURRENT AQI         : {current_aqi}")
    print(f"Category            : {current_category}")
    print(f"Dominant Pollutant  : {current_dominant}")

    print(f"\nRecommendation      : {current_message}")

    # --------------------------------------------------------
    # DISPLAY TOMORROW AQI
    # --------------------------------------------------------

    print("\n" + "=" * 60)
    print("                TOMORROW'S FORECAST")
    print("=" * 60)

    if tomorrow_pm25 is not None:

        print(f"Average PM2.5      : {tomorrow_pm25:.2f} µg/m³")
        print(f"Average PM10       : {tomorrow_pm10:.2f} µg/m³")

        print(f"\nPM2.5 Sub-index     : {tomorrow_pm25_index}")
        print(f"PM10 Sub-index      : {tomorrow_pm10_index}")

        print(f"\nTOMORROW AQI        : {tomorrow_aqi}")
        print(f"Category            : {tomorrow_category}")
        print(f"Dominant Pollutant  : {tomorrow_dominant}")

        print(f"\nRecommendation      : {tomorrow_message}")

    else:

        print("Tomorrow's forecast data is not available.")

    print("\n" + "=" * 60)


# ============================================================
# START PROGRAM
# ============================================================

if __name__ == "__main__":
    main()
