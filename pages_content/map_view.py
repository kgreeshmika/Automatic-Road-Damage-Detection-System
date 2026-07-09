"""
Map View Page Content
"""

import streamlit as st
import folium
from folium.plugins import MarkerCluster, HeatMap, MiniMap, Fullscreen
from utils.database_enhanced import get_all_detections, get_all_citizen_reports

# ===== PRO FEATURES HELPERS =====

severity_weight = {
    "Low": 1,
    "Moderate": 2,
    "Severe": 3,
    "Critical": 5
}

severity_colors = {
    "Low": "green",
    "Moderate": "orange",
    "Severe": "red",
    "Critical": "darkred"
}

status_colors = {
    "Pending": "orange",
    "In Progress": "blue",
    "Resolved": "green"
}

def render():
    """Render map view page"""

    st.markdown("""
<div class="hero">

<div style="font-size:75px;">
🗺️
</div>

<h1>
Road Damage GIS Dashboard
</h1>

<p style="
font-size:19px;
color:#cbd5e1;
max-width:850px;
margin:auto;
line-height:1.8;
">

Visualize AI detections and citizen complaints on an
interactive GIS map with clustering,
heatmaps,
severity analysis,
and municipality insights.

</p>

<br>

<div style="
display:flex;
justify-content:center;
gap:15px;
flex-wrap:wrap;
">

<span class="glass-badge">
📍 Live GPS
</span>

<span class="glass-badge">
🔥 Heatmap
</span>

<span class="glass-badge">
🤖 AI Reports
</span>

<span class="glass-badge">
🛰 GIS Ready
</span>

</div>

</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Settings
    st.markdown("""
            <div class="card">
                <h3 style="margin-top:0;">
                Map Settings
                </h3>
            """, unsafe_allow_html=True)

    settings_col1, settings_col2, settings_col3 = st.columns(3)

    with settings_col1:
        show_ai_detections = st.checkbox("Show AI Detections", value=True)
        show_citizen_reports = st.checkbox("Show Citizen Reports", value=True)

    with settings_col2:
        show_heatmap = st.checkbox("Show Heatmap", value=True)
        show_markers = st.checkbox("Show Markers", value=True)

    with settings_col3:
        status_filter = st.multiselect(
            "Status Filter",
            ["Pending", "In Progress", "Resolved"],
            default=["Pending", "In Progress"]
        )

    st.markdown('</div>', unsafe_allow_html=True)

    # Fetch data
    detections = get_all_detections()
    citizen_reports = get_all_citizen_reports()

    # Filter locations
    all_locations = []

    if show_ai_detections:
        for detection in detections:
            if len(detection) > 8 and detection[7] and detection[8]:
                all_locations.append({
                    'id': detection[0],
                    'latitude': detection[7],
                    'longitude': detection[8],
                    'pothole_count': detection[3],
                    'severity': detection[4],
                    'status': detection[5],
                    'address': detection[9] if len(detection) > 9 else None,
                    'type': 'AI Detection'
                })

    if show_citizen_reports:
        for report in citizen_reports:
            if report[6] and report[7]:
                report_status = report[11]
                if report_status in status_filter:
                    all_locations.append({
                        'id': report[0],
                        'complaint_id': report[1],
                        'latitude': report[6],
                        'longitude': report[7],
                        'pothole_count': 1,
                        'priority': report[10],
                        'status': report_status,
                        'address': report[5],
                        'type': 'Citizen Report',
                        'reporter': report[2]
                    })

    # Statistics
    st.markdown("<br>", unsafe_allow_html=True)

    stat_col1, stat_col2, stat_col3, stat_col4,stat_col5= st.columns(5)

    ai_count = len([l for l in all_locations if l['type'] == 'AI Detection'])
    citizen_count = len([l for l in all_locations if l['type'] == 'Citizen Report'])

    pending_count = len([
                        l for l in all_locations
                        if l["status"] == "Pending"
                        ])
    resolved_count = len([
                    l for l in all_locations
                    if l["status"] == "Resolved"
                    ])
    health = 100
    if len(all_locations):
        health -= pending_count * 2
        health -= ai_count * 1
        health += resolved_count * 1  
    health = max(0, min(100, int(health)))

    with stat_col5:
        st.markdown(f"""
    <div class="dashboard-card">

    <p>Road Health</p>

    <h3>{health}/100</h3>

    </div>
    """, unsafe_allow_html=True)  

    with stat_col1:
        st.markdown(f"""
        <div class="dashboard-card">
            <p>Total Locations</p>
            <h3>{len(all_locations)}</h3>
        </div>
        """, unsafe_allow_html=True)

    with stat_col2:
        st.markdown(f"""
        <div class="dashboard-card">
            <p>AI Detections</p>
            <h3>{ai_count}</h3>
        </div>
        """, unsafe_allow_html=True)

    with stat_col3:
        st.markdown(f"""
        <div class="dashboard-card">
            <p>Citizen Reports</p>
            <h3>{citizen_count}</h3>
        </div>
        """, unsafe_allow_html=True)

    with stat_col4:
        st.markdown(f"""
    <div class="dashboard-card">
        <p>Pending</p>
        <h3>{pending_count}</h3>
    </div>
    """, unsafe_allow_html=True)
    

    st.markdown("## 🌍 City Road Health")

    # ===== TOP 5 WORST ROADS =====
    st.markdown("## 🚨 Top 5 Worst Road Spots")

    worst = sorted(
        all_locations,
        key=lambda x: (
        severity_weight.get(x.get("severity", "Low"), 1)
        * x.get("pothole_count", 1)
        ),
        reverse=True
    )[:5]

    for i, w in enumerate(worst, 1):
        st.markdown(f"""
        <div class="dashboard-card">
        <b>#{i} {w['type']}</b><br>
        Severity: {w.get('severity', 'N/A')}<br>
        Potholes: {w.get('pothole_count', 1)}<br>
        Lat/Lon: {w['latitude']:.4f}, {w['longitude']:.4f}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("## 🧠 Smart Road Risk Score")

    risk_score = 0

    for l in all_locations:
        base = severity_weight.get(l.get("severity", "Low"), 1)
        risk_score += base * l.get("pothole_count", 1)

    risk_score = min(100, risk_score)

    st.progress(risk_score / 100)

    if risk_score < 20:
        st.success("Low risk network")
    elif risk_score < 50:
        st.info("Moderate risk zones present")
    elif risk_score < 80:
        st.warning("High-risk road network detected")
    else:
        st.error("Critical infrastructure failure risk")

    st.progress(health/100)

    if health>80:
        st.success("Road network is in excellent condition.")

    elif health>60:
        st.info("Road network is stable.")

    elif health>40:
        st.warning("Several roads require maintenance.")

    else:
        st.error("Critical road conditions detected.")

        st.markdown(f"""
        <div class="dashboard-card" style="background: linear-gradient(135deg, #ffc107 0%, #ff9800 100%);">
            <p>Pending</p>
            <h3>{pending_count}</h3>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Map
    if all_locations:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Interactive Map")

        # Create map
        center_lat = sum([l['latitude'] for l in all_locations]) / len(all_locations)
        center_lon = sum([l['longitude'] for l in all_locations]) / len(all_locations)

        m = folium.Map(
            location=[center_lat, center_lon],
            zoom_start=12,
            tiles='OpenStreetMap'
        )
        from folium import FeatureGroup

        low_layer = FeatureGroup(name="Low Risk")
        med_layer = FeatureGroup(name="Moderate Risk")
        high_layer = FeatureGroup(name="High Risk")
        critical_layer = FeatureGroup(name="Critical Risk")
        MiniMap(toggle_display=True).add_to(m)
        Fullscreen().add_to(m)

        # Add markers
        if show_markers:
            
            
            def get_icon(location):
                if location["type"] == "AI Detection":
                    return folium.Icon(
                        color=severity_colors.get(location.get("severity", "Low"), "blue"),
                        icon="warning-sign",
                        prefix="glyphicon"
                    )
                else:
                    return folium.Icon(
                        color=status_colors.get(location["status"], "gray"),
                        icon="user",
                        prefix="glyphicon"
                    )

            for location in all_locations:
                if location['type'] == 'AI Detection':
                    popup_html = f"""
                    <div style="font-family: Arial; width: 250px;">
                        <h4>🤖 AI Detection #{location['id']}</h4>
                        <hr>
                        <p><b>Potholes:</b> {location['pothole_count']}</p>
                        <p><b>Severity:</b> {location.get('severity', 'Low')}</p>
                        <p><b>Status:</b> {location['status']}</p>
                    </div>
                    """

                else:
                    popup_html = f"""
                    <div style="font-family: Arial; width: 250px;">
                        <h4>👤 Complaint #{location.get('complaint_id', location['id'])}</h4>
                        <hr>
                        <p><b>Reporter:</b> {location.get('reporter', 'Anonymous')}</p>
                        <p><b>Priority:</b> {location.get('priority', 'Medium')}</p>
                        <p><b>Status:</b> {location['status']}</p>
                        <p><b>Location:</b> {location['address']}</p>
                    </div>
                    """
                severity = location.get("severity", "Low")
                if severity == "Low":
                    layer = low_layer
                elif severity == "Moderate":
                    layer = med_layer
                elif severity == "Severe":
                    layer = high_layer
                else:
                    layer = critical_layer
                folium.Marker(
                    location=[location['latitude'], location['longitude']],
                    popup=folium.Popup(popup_html, max_width=300),
                    icon=get_icon(location)
                ).add_to(layer)
            low_layer.add_to(m)
            med_layer.add_to(m)
            high_layer.add_to(m)
            critical_layer.add_to(m)

            folium.LayerControl().add_to(m)

        # Add heatmap
        if show_heatmap and all_locations:
            heatmap_data = []
            for d in all_locations:
                weight = 1
                if d.get("severity") in severity_weight:
                    weight = severity_weight.get(d.get("severity", "Low"), 1)
                if d.get("type") == "AI Detection":
                    weight *= max(1, d.get("pothole_count", 1))
                heatmap_data.append([
                        d["latitude"],
                        d["longitude"],
                        weight
                    ])
    

            HeatMap(
                heatmap_data,
                min_opacity=0.3,
                max_opacity=0.8,
                radius=15,
                blur=20
            ).add_to(m)

        # Render map
        st.components.v1.html(m._repr_html_(), height=600)

        st.markdown("## 📌 Location Inspector")

        selected_index = st.selectbox(
            "Select a road issue",
            options=list(range(len(all_locations))),
            format_func=lambda i: f"{all_locations[i]['type']} | {all_locations[i].get('severity','N/A')} | #{i}"
            )

        if all_locations:
            selected = all_locations[selected_index]
        else:
            selected = None

        st.markdown("### Details Panel")
        if selected:
            st.json(selected)

        st.markdown("## 🎨 Severity Legend")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.success("🟢 Low")
        with c2:
            st.info("🟠 Moderate")
        with c3:
            st.warning("🔴 Severe")
        with c4:
            st.error("🚨 Critical")
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("## 🤖 AI Map Insights")
        critical = len([
            l for l in all_locations
            if l.get("severity") == "Critical"
            ])
        if critical == 0:
            st.success(
                    "No critical damage hotspots detected. Road conditions remain acceptable."
                    )
        elif critical < 5:
            st.warning(
                        f"{critical} critical locations detected. Schedule repairs this week."
                        )
        else:
            st.error(
                    f"{critical} critical hotspots found. Immediate maintenance is recommended."
                )
        st.markdown('</div>', unsafe_allow_html=True)

    else:
        st.warning("""
        📍 **No Location Data Available**

        To see issues on the map:
        1. Add location information when detecting images
        2. Submit complaints with GPS coordinates
        """)
