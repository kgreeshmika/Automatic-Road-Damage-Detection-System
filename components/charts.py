"""
Chart and visualization components using Plotly
"""
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import pandas as pd

def create_severity_pie_chart(severity_counts):
    """Create a pie chart for severity distribution"""
    colors = {
        "Minor": "#ffc107",
        "Moderate": "#fd7e14",
        "Severe": "#dc3545",
        "Critical": "#6f42c1"
    }

    labels = list(severity_counts.keys())
    values = list(severity_counts.values())
    chart_colors = [colors.get(label, "#6c757d") for label in labels]

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        marker=dict(colors=chart_colors),
        hole=0.4,
        textinfo='label+percent',
        textfont_size=14
    )])

    fig.update_layout(
        title="Severity Distribution",
        showlegend=True,
        height=400,
        margin=dict(t=50, b=0, l=0, r=0)
    )

    return fig

def create_status_bar_chart(status_counts):
    """Create a bar chart for status distribution"""
    colors = {
        "Pending": "#ffc107",
        "Under Inspection": "#17a2b8",
        "Repair in Progress": "#fd7e14",
        "Resolved": "#28a745"
    }

    statuses = list(status_counts.keys())
    counts = list(status_counts.values())
    chart_colors = [colors.get(status, "#6c757d") for status in statuses]

    fig = go.Figure(data=[go.Bar(
        x=statuses,
        y=counts,
        marker_color=chart_colors,
        text=counts,
        textposition='auto',
    )])

    fig.update_layout(
        title="Status Distribution",
        xaxis_title="Status",
        yaxis_title="Count",
        height=400,
        showlegend=False
    )

    return fig

def create_timeline_chart(detections_data):
    """Create a timeline chart showing detections over time"""
    if not detections_data:
        return None

    # Convert to DataFrame with correct column mapping
    # get_all_detections returns: id, uploaded_image, detected_image, number_of_potholes,
    #                             severity, status, timestamp, latitude, longitude, address, reported_by
    df = pd.DataFrame(detections_data, columns=[
        'id', 'uploaded_image', 'detected_image', 'pothole_count',
        'severity', 'status', 'timestamp', 'latitude', 'longitude', 'address', 'reported_by'
    ])

    # Parse timestamps
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date

    # Group by date
    daily_counts = df.groupby('date')['pothole_count'].sum().reset_index()

    fig = go.Figure(data=[go.Scatter(
        x=daily_counts['date'],
        y=daily_counts['pothole_count'],
        mode='lines+markers',
        line=dict(color='#667eea', width=3),
        marker=dict(size=8, color='#764ba2'),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.2)'
    )])

    fig.update_layout(
        title="Pothole Detection Trend",
        xaxis_title="Date",
        yaxis_title="Potholes Detected",
        height=400,
        hovermode='x unified'
    )

    return fig

def create_severity_trend_chart(detections_data):
    """Create a stacked area chart for severity trends over time"""
    if not detections_data:
        return None

    # Correct column mapping based on get_all_detections()
    df = pd.DataFrame(detections_data, columns=[
        'id', 'uploaded_image', 'detected_image', 'pothole_count',
        'severity', 'status', 'timestamp', 'latitude', 'longitude', 'address', 'reported_by'
    ])

    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date

    # Pivot data
    severity_by_date = df.groupby(['date', 'severity']).size().reset_index(name='count')
    severity_pivot = severity_by_date.pivot(index='date', columns='severity', values='count').fillna(0)

    fig = go.Figure()

    colors = {
        "Minor": "#ffc107",
        "Moderate": "#fd7e14",
        "Severe": "#dc3545",
        "Critical": "#6f42c1"
    }

    for severity in severity_pivot.columns:
        fig.add_trace(go.Scatter(
            x=severity_pivot.index,
            y=severity_pivot[severity],
            mode='lines',
            name=severity,
            stackgroup='one',
            line=dict(width=0.5, color=colors.get(severity, "#6c757d")),
            fillcolor=colors.get(severity, "#6c757d")
        ))

    fig.update_layout(
        title="Severity Trends Over Time",
        xaxis_title="Date",
        yaxis_title="Number of Detections",
        height=400,
        hovermode='x unified'
    )

    return fig

def create_gauge_chart(value, max_value, title="Progress"):
    """Create a gauge chart for progress visualization"""
    percentage = (value / max_value * 100) if max_value > 0 else 0

    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=percentage,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title, 'font': {'size': 20}},
        delta={'reference': 50},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "#667eea"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 30], 'color': '#dc3545'},
                {'range': [30, 70], 'color': '#ffc107'},
                {'range': [70, 100], 'color': '#28a745'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))

    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig

def create_heatmap_data(detections_data):
    """Prepare heatmap data for map visualization"""
    # This would be used with folium for geographic heatmaps
    # Returns list of [lat, lon, intensity] for each detection
    heatmap_data = []

    for detection in detections_data:
        # In real implementation, you'd have lat/lon in database
        # For now, return empty list
        pass

    return heatmap_data

def create_comparison_chart(current_stats, previous_stats):
    """Create a comparison chart between current and previous period"""
    categories = ['Total Potholes', 'Resolved', 'Pending', 'Critical']

    current_values = [
        current_stats.get('total_potholes', 0),
        current_stats.get('resolved_potholes', 0),
        current_stats.get('pending_potholes', 0),
        current_stats.get('critical_count', 0)
    ]

    previous_values = [
        previous_stats.get('total_potholes', 0),
        previous_stats.get('resolved_potholes', 0),
        previous_stats.get('pending_potholes', 0),
        previous_stats.get('critical_count', 0)
    ]

    fig = go.Figure(data=[
        go.Bar(name='Current Period', x=categories, y=current_values, marker_color='#667eea'),
        go.Bar(name='Previous Period', x=categories, y=previous_values, marker_color='#764ba2')
    ])

    fig.update_layout(
        title="Period Comparison",
        barmode='group',
        height=400,
        xaxis_title="Metrics",
        yaxis_title="Count"
    )

    return fig
