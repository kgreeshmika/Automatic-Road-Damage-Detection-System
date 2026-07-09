"""
Shared UI styling and components for consistent design across the application
"""

import streamlit as st

# Color scheme
PRIMARY_COLOR = "#667eea"
SECONDARY_COLOR = "#764ba2"
SUCCESS_COLOR = "#28a745"
WARNING_COLOR = "#ffc107"
DANGER_COLOR = "#dc3545"
INFO_COLOR = "#17a2b8"

def apply_custom_css():
    """Apply custom CSS for consistent styling"""
    st.markdown("""
    <style>
    /* Main container styling */
    .main {
        padding: 2rem;
    }

    /* Card styling */
    .card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin-bottom: 1.5rem;
    }

    /* Page header */
    .page-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        text-align: center;
    }

    .page-header h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 600;
    }

    .page-header p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.95;
    }

    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.9rem;
    }

    .status-pending {
        background: #ffc107;
        color: #000;
    }

    .status-in-progress {
        background: #17a2b8;
        color: white;
    }

    .status-resolved {
        background: #28a745;
        color: white;
    }

    /* Button styling */
    .stButton>button {
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.3s ease;
    }

    /* Metric cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
    }

    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0.5rem 0;
    }

    .metric-label {
        font-size: 1rem;
        opacity: 0.9;
    }

    /* Sidebar styling */
    .css-1d391kg {
        padding-top: 2rem;
    }

    /* Info boxes */
    .info-box {
        background: #e7f3ff;
        border-left: 4px solid #17a2b8;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }

    .success-box {
        background: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }

    .warning-box {
        background: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }

    /* Navigation cards */
    .nav-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        cursor: pointer;
        height: 100%;
    }

    .nav-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 4px 16px rgba(0,0,0,0.15);
    }

    .nav-card-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }

    .nav-card-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        color: #2c3e50;
    }

    .nav-card-desc {
        font-size: 0.95rem;
        color: #6c757d;
    }
    </style>
    """, unsafe_allow_html=True)

def page_header(title, description, icon=""):
    """Display consistent page header"""
    st.markdown(f"""
    <div class="page-header">
        <h1>{icon} {title}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)

def status_badge(status):
    """Display status badge with appropriate color"""
    status_lower = status.lower()
    if "pending" in status_lower:
        css_class = "status-pending"
    elif "progress" in status_lower or "review" in status_lower:
        css_class = "status-in-progress"
    elif "resolved" in status_lower:
        css_class = "status-resolved"
    else:
        css_class = "status-pending"

    return f'<span class="status-badge {css_class}">{status}</span>'

def metric_card(label, value, icon=""):
    """Display metric card"""
    return f"""
    <div class="metric-card">
        <div class="metric-label">{icon} {label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """
    
def info_box(message, box_type="info"):
    """Display info/success/warning box"""
    return f'<div class="{box_type}-box">{message}</div>'

def navigation_card(icon, title, description):
    """Display navigation card"""
    return f"""
    <div class="nav-card">
        <div class="nav-card-icon">{icon}</div>
        <div class="nav-card-title">{title}</div>
        <div class="nav-card-desc">{description}</div>
    </div>
    """
