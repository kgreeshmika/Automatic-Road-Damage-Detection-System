"""
Map visualization components using Folium
"""
import folium
from folium.plugins import HeatMap, MarkerCluster
import streamlit as st
from streamlit_folium import folium_static

def create_base_map(center_location=[28.6139, 77.2090], zoom_start=12):
    """Create a base folium map"""
    m = folium.Map(
        location=center_location,
        zoom_start=zoom_start,
        tiles='OpenStreetMap'
    )
    return m

def add_pothole_markers(map_obj, detections_with_location):
    """Add markers for each pothole detection on the map"""
    marker_cluster = MarkerCluster().add_to(map_obj)

    severity_colors = {
        "Minor": "green",
        "Moderate": "orange",
        "Severe": "red",
        "Critical": "darkred"
    }

    for detection in detections_with_location:
        lat = detection.get('latitude')
        lon = detection.get('longitude')
        severity = detection.get('severity', 'Minor')
        pothole_count = detection.get('pothole_count', 0)
        status = detection.get('status', 'Pending')
        detection_id = detection.get('id', 0)

        if lat and lon:
            popup_html = f"""
            <div style="font-family: Arial; width: 200px;">
                <h4 style="margin: 0; color: #2c3e50;">Detection #{detection_id}</h4>
                <hr style="margin: 5px 0;">
                <p><b>Potholes:</b> {pothole_count}</p>
                <p><b>Severity:</b> <span style="color: {severity_colors.get(severity, 'gray')};">{severity}</span></p>
                <p><b>Status:</b> {status}</p>
            </div>
            """

            folium.Marker(
                location=[lat, lon],
                popup=folium.Popup(popup_html, max_width=250),
                icon=folium.Icon(
                    color=severity_colors.get(severity, 'gray'),
                    icon='exclamation-triangle',
                    prefix='fa'
                )
            ).add_to(marker_cluster)

    return map_obj

def add_heatmap_layer(map_obj, heatmap_data):
    """Add a heatmap layer to show pothole concentration"""
    if heatmap_data:
        HeatMap(
            heatmap_data,
            min_opacity=0.3,
            max_opacity=0.8,
            radius=15,
            blur=20,
            gradient={
                0.0: 'blue',
                0.5: 'yellow',
                0.7: 'orange',
                1.0: 'red'
            }
        ).add_to(map_obj)

    return map_obj

def render_map(map_obj):
    """Render the folium map in Streamlit"""
    folium_static(map_obj, width=1200, height=600)

def create_pothole_map(detections_with_location, show_heatmap=True):
    """Create a complete pothole visualization map"""
    # Create base map
    if detections_with_location:
        # Calculate center from detections
        lats = [d['latitude'] for d in detections_with_location if d.get('latitude')]
        lons = [d['longitude'] for d in detections_with_location if d.get('longitude')]

        if lats and lons:
            center_lat = sum(lats) / len(lats)
            center_lon = sum(lons) / len(lons)
            center = [center_lat, center_lon]
        else:
            center = [28.6139, 77.2090]  # Default to Delhi
    else:
        center = [28.6139, 77.2090]

    m = create_base_map(center_location=center, zoom_start=12)

    # Add markers
    m = add_pothole_markers(m, detections_with_location)

    # Add heatmap if requested
    if show_heatmap and detections_with_location:
        heatmap_data = [
            [d['latitude'], d['longitude'], d.get('pothole_count', 1)]
            for d in detections_with_location
            if d.get('latitude') and d.get('longitude')
        ]
        m = add_heatmap_layer(m, heatmap_data)

    return m

def get_location_from_address(address):
    """
    Geocode an address to get latitude and longitude
    Note: Requires geopy library
    """
    try:
        from geopy.geocoders import Nominatim
        geolocator = Nominatim(user_agent="road_damage_detection")
        location = geolocator.geocode(address)
        if location:
            return location.latitude, location.longitude
    except:
        pass
    return None, None
