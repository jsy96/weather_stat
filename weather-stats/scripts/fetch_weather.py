#!/usr/bin/env python3
"""
Fetch historical weather data from Open-Meteo API
"""

import sys
import json
import argparse
from datetime import datetime, timedelta
from urllib.request import urlopen
from urllib.parse import urlencode

def get_coordinates(location_name):
    """Get latitude and longitude for a location using Open-Meteo Geocoding API"""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        'name': location_name,
        'count': 1,
        'language': 'zh',
        'format': 'json'
    }

    try:
        with urlopen(f"{url}?{urlencode(params)}") as response:
            data = json.loads(response.read().decode())
            if data.get('results'):
                result = data['results'][0]
                return result['latitude'], result['longitude'], result.get('name', location_name)
            else:
                return None, None, None
    except Exception as e:
        print(f"Error getting coordinates: {e}", file=sys.stderr)
        return None, None, None

def fetch_historical_weather(lat, lon, start_date, end_date):
    """Fetch historical weather data from Open-Meteo"""
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        'latitude': lat,
        'longitude': lon,
        'start_date': start_date,
        'end_date': end_date,
        'daily': 'temperature_2m_max,temperature_2m_min',
        'timezone': 'auto',
        'temperature_unit': 'celsius'
    }

    try:
        with urlopen(f"{url}?{urlencode(params)}") as response:
            data = json.loads(response.read().decode())

            if 'daily' not in data:
                return []

            daily = data['daily']
            dates = daily.get('time', [])
            temp_max = daily.get('temperature_2m_max', [])
            temp_min = daily.get('temperature_2m_min', [])

            weather_data = []
            for date, tmax, tmin in zip(dates, temp_max, temp_min):
                if tmax is not None and tmin is not None:
                    weather_data.append({
                        'date': date,
                        'temp_max': tmax,
                        'temp_min': tmin
                    })

            return weather_data
    except Exception as e:
        print(f"Error fetching weather data: {e}", file=sys.stderr)
        return []

def main():
    parser = argparse.ArgumentParser(description='Fetch historical weather data')
    parser.add_argument('location', help='Location name (e.g., Beijing, Shanghai)')
    parser.add_argument('start_date', help='Start date (YYYY-MM-DD)')
    parser.add_argument('end_date', help='End date (YYYY-MM-DD)')
    parser.add_argument('--output', '-o', help='Output JSON file path')

    args = parser.parse_args()

    # Validate dates
    try:
        datetime.strptime(args.start_date, '%Y-%m-%d')
        datetime.strptime(args.end_date, '%Y-%m-%d')
    except ValueError:
        print("Error: Invalid date format. Use YYYY-MM-DD", file=sys.stderr)
        sys.exit(1)

    # Get coordinates
    print(f"Fetching coordinates for '{args.location}'...")
    lat, lon, resolved_name = get_coordinates(args.location)

    if lat is None:
        print(f"Error: Location '{args.location}' not found", file=sys.stderr)
        sys.exit(1)

    print(f"Found: {resolved_name} ({lat:.4f}, {lon:.4f})")

    # Fetch weather data
    print(f"Fetching weather data from {args.start_date} to {args.end_date}...")
    weather_data = fetch_historical_weather(lat, lon, args.start_date, args.end_date)

    if not weather_data:
        print("Error: No weather data found", file=sys.stderr)
        sys.exit(1)

    result = {
        'location': resolved_name,
        'latitude': lat,
        'longitude': lon,
        'start_date': args.start_date,
        'end_date': args.end_date,
        'data': weather_data
    }

    # Output
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        print(f"Data saved to {args.output}")
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
