import folium
import re
import os
import time
from seleniumbase import Driver

# Sample tracking data: a list of (latitude, longitude) tuples
tracking_path_coords = []

# Read coordinates from the input file
with open("./input.txt") as f:
    for line in f:
        line = re.sub(r',', '.', line)
        lat = re.search(r'(-\d*\.\d*)\s(-\d*\.\d*)', line)
        if lat:
            lat_val = float(lat.group(1))
            log_val = float(lat.group(2))
            tracking_path_coords.append((lat_val, log_val))

# Ensure there are coordinates
if not tracking_path_coords:
    raise ValueError("No valid tracking coordinates found.")

# 1. Create a map object and fit it to all points
map_tracking = folium.Map(location=tracking_path_coords[0], zoom_start=13)

# 2. Draw the tracking path as a PolyLine
folium.PolyLine(
    locations=tracking_path_coords,
    color='purple',        # Color of the line
    weight=4,             # Thickness of the line
    opacity=0.8           # Opacity
).add_to(map_tracking)

# 3. Add markers for key points
# Marker for the start point
folium.Marker(
    location=tracking_path_coords[0],
    popup='Start Point',
    icon=folium.Icon(color='green')
).add_to(map_tracking)

# Marker for the end point
folium.Marker(
    location=tracking_path_coords[-1],
    popup='End Point',
    icon=folium.Icon(color='red')
).add_to(map_tracking)

# Add markers for intermediate points
for t in tracking_path_coords[1:-1]:  # Exclude start and end points
    folium.Marker(
        location=t,
        popup='Point',
        icon=folium.Icon(color='orange')
    ).add_to(map_tracking)

# 4. Fit the map to show all points
map_tracking.fit_bounds(tracking_path_coords)  # Automatically zoom out to show all points.

# 5. Save the map to an HTML file
output_file = "tracking_map.html"
map_tracking.save(output_file)

print(f"Interactive map saved to {output_file}. Open this file in your browser.")

# Use SeleniumBase to take a screenshot of the map
d = Driver(
    browser='chrome',
    uc=True,
    headless2=False,
    do_not_track=True,
    chromium_arg="--ignore-ssl-errors=yes",
)
d.get(f'file://{os.path.join(os.getcwd(), output_file)}')
time.sleep(2)
d.save_screenshot("tracking_map.png")
d.close()

