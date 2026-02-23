import folium


# Sample tracking data: a list of (latitude, longitude) tuples
# Example: a short walk around Paris (fictional data for demonstration)
tracking_path_coords = [

(-21.19536,-47.84096),
(-21.13062,-47.84901),
(-21.20055,-47.84044),
(-21.15445471,-47.8094525),
(-21.1880075,-47.7583368),
(-21.15469373,-47.79488191),
(-21.1513182,-47.8042503),
(-21.12855285,-47.78609517),
(-21.1397706,-47.7887411),
(-21.1987643,-47.8077941),
(-21.1558499,-47.8197648),
(-21.1985189,-47.8542308),
(-21.18089949,-47.81839419),
(-21.1751464,-47.7929336),
(-21.20289601,-47.82863404),
(-21.1591781,-47.7960773),
(-21.17155211,-47.7877203),
(-21.1472246,-47.8175595),
(-21.22057619,-47.7756529),
(-21.1364149,-47.75966212),
(-21.1956408,-47.7776094),
(-21.1258122,-47.8262545),
(-21.217787,-47.7890873),
(-21.1724053,-47.7241894),
(-21.1676491,-47.7525883),
(-21.1371317,-47.7606677),
(-21.11447866,-47.83018515),
(-21.1470407,-47.8063136),
(-21.1211506,-47.7773409),
(-21.1747633,-47.7839683),
(-21.1781884,-47.778026),
(-21.2248505,-47.8326347),
(-21.1772355,-47.7983051),
(-21.2304471,-47.81809911),



#     (48.8585, 2.2945), # Eiffel Tower
#     (48.8577, 2.2902), # Port de Suffren
#     (48.8710, 2.3036), # Av. Champs Élysées
#     (48.8739, 2.2950), # Arc de Triomphe
#     (48.8867, 2.3431), # Sacre Coeur
#     (48.8607, 2.3376), # Louvre
#     (48.8531, 2.3498)  # Notre Dame
]

# 1. Create a map object
# Center the map at the approximate average location or the start point
# The map will be saved as an HTML file.
center_location = tracking_path_coords[0]
map_tracking = folium.Map(location=center_location, zoom_start=13)

# 2. Draw the tracking path as a PolyLine
# Use the PolyLine method to connect all the points in order
folium.PolyLine(
    locations=tracking_path_coords,
    color='purple',        # Color of the line
    weight=4,            # Thickness of the line
    opacity=0.8          # Opacity
).add_to(map_tracking)

# 3. Add markers for key points (optional, but helpful)
# Add a marker at the start
folium.Marker(
    location=tracking_path_coords[0],
    popup='Start Point',
    icon=folium.Icon(color='green')
).add_to(map_tracking)

# Add a marker at the end
folium.Marker(
    location=tracking_path_coords[-1],
    popup='End Point',
    icon=folium.Icon(color='red')
).add_to(map_tracking)

for t in tracking_path_coords:
    if t == tracking_path_coords[0] or t == tracking_path_coords[-1]:
        continue
    folium.Marker(
        location=t,
        popup='Point',
        icon=folium.Icon(color='orange')
    ).add_to(map_tracking)


# 4. Save the map to an HTML file
output_file = "tracking_map.html"
map_tracking.save(output_file)

print(f"Interactive map saved to {output_file}. Open this file in your browser.")

