#!/usr/bin/env python3
"""
Generate temperature chart from weather data
"""

import sys
import json
import argparse
from datetime import datetime

def generate_svg_chart(weather_data, location, width=800, height=400):
    """Generate SVG chart from weather data"""

    if not weather_data:
        return None

    # Extract data
    dates = [datetime.strptime(d['date'], '%Y-%m-%d') for d in weather_data]
    temps_max = [d['temp_max'] for d in weather_data]
    temps_min = [d['temp_min'] for d in weather_data]

    # Calculate chart dimensions
    margin = 60
    chart_width = width - 2 * margin
    chart_height = height - 2 * margin

    # Find temperature range
    all_temps = temps_max + temps_min
    temp_min = min(all_temps)
    temp_max = max(all_temps)
    temp_range = temp_max - temp_min or 1

    # Add some padding
    temp_min -= temp_range * 0.1
    temp_max += temp_range * 0.1
    temp_range = temp_max - temp_min

    # Function to map date to x coordinate
    def get_x(date):
        if len(dates) <= 1:
            return margin + chart_width / 2
        date_min = min(dates)
        date_max = max(dates)
        date_range = (date_max - date_min).total_seconds() or 1
        return margin + ((date - date_min).total_seconds() / date_range) * chart_width

    # Function to map temperature to y coordinate
    def get_y(temp):
        return height - margin - ((temp - temp_min) / temp_range) * chart_height

    # Generate SVG
    svg_lines = [
        f'<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">',
        f'  <!-- Background -->',
        f'  <rect width="100%" height="100%" fill="#f8f9fa"/>',
        f'',
        f'  <!-- Title -->',
        f'  <text x="{width/2}" y="30" font-family="Arial, sans-serif" font-size="16" font-weight="bold" text-anchor="middle" fill="#333">',
        f'    {location} - 气温统计',
        f'  </text>',
        f'',
        f'  <!-- Grid lines and labels -->',
    ]

    # Generate horizontal grid lines
    num_grid = 5
    for i in range(num_grid + 1):
        temp = temp_min + (temp_range * i / num_grid)
        y = get_y(temp)
        svg_lines.append(f'  <line x1="{margin}" y1="{y}" x2="{width-margin}" y2="{y}" stroke="#ddd" stroke-width="1"/>')
        svg_lines.append(f'  <text x="{margin-10}" y="{y+5}" font-family="Arial, sans-serif" font-size="12" text-anchor="end" fill="#666">{temp:.1f}°C</text>')

    svg_lines.append('')
    svg_lines.append(f'  <!-- Date labels -->')

    # Generate date labels
    date_labels = min(8, len(dates))
    for i in range(date_labels):
        idx = int(i * (len(dates) - 1) / (date_labels - 1))
        x = get_x(dates[idx])
        date_str = dates[idx].strftime('%m-%d')
        svg_lines.append(f'  <text x="{x}" y="{height-margin+20}" font-family="Arial, sans-serif" font-size="11" text-anchor="middle" fill="#666">{date_str}</text>')

    svg_lines.append('')
    svg_lines.append(f'  <!-- Temperature lines -->')

    # Generate max temperature line
    max_points = ' '.join([f'{get_x(date)},{get_y(temp)}' for date, temp in zip(dates, temps_max)])
    svg_lines.append(f'  <polyline points="{max_points}" fill="none" stroke="#dc3545" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')

    # Generate min temperature line
    min_points = ' '.join([f'{get_x(date)},{get_y(temp)}' for date, temp in zip(dates, temps_min)])
    svg_lines.append(f'  <polyline points="{min_points}" fill="none" stroke="#0d6efd" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')

    svg_lines.append('')
    svg_lines.append(f'  <!-- Legend -->')
    svg_lines.append(f'  <rect x="{width-120}" y="10" width="15" height="15" fill="#dc3545"/>')
    svg_lines.append(f'  <text x="{width-100}" y="22" font-family="Arial, sans-serif" font-size="12" fill="#333">最高气温</text>')
    svg_lines.append(f'  <rect x="{width-120}" y="30" width="15" height="15" fill="#0d6efd"/>')
    svg_lines.append(f'  <text x="{width-100}" y="42" font-family="Arial, sans-serif" font-size="12" fill="#333">最低气温</text>')

    svg_lines.append('')
    svg_lines.append('</svg>')

    return '\n'.join(svg_lines)

def main():
    parser = argparse.ArgumentParser(description='Generate temperature chart from weather data')
    parser.add_argument('input', help='Input JSON file path')
    parser.add_argument('output', help='Output SVG file path')
    parser.add_argument('--width', type=int, default=800, help='Chart width in pixels')
    parser.add_argument('--height', type=int, default=400, help='Chart height in pixels')

    args = parser.parse_args()

    # Read input data
    try:
        with open(args.input, 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error reading input file: {e}", file=sys.stderr)
        sys.exit(1)

    location = data.get('location', 'Unknown')
    weather_data = data.get('data', [])

    if not weather_data:
        print("Error: No weather data in input", file=sys.stderr)
        sys.exit(1)

    # Generate chart
    print(f"Generating chart...")
    svg = generate_svg_chart(weather_data, location, args.width, args.height)

    if not svg:
        print("Error: Failed to generate chart", file=sys.stderr)
        sys.exit(1)

    # Save to file
    try:
        with open(args.output, 'w') as f:
            f.write(svg)
        print(f"Chart saved to {args.output}")
    except Exception as e:
        print(f"Error saving chart: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
