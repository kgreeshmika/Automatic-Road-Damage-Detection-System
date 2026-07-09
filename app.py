"""
Main Application Entry Point - Website Style
Single page app with top navigation
"""

import streamlit as st
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

# Import utilities
from utils.global_styles import get_global_css
from utils.navigation import create_navbar, render_page_content
from utils.database_enhanced import init_database

# Page configuration
st.set_page_config(
    page_title="Road Damage Detection System",
    page_icon="🛣️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize database
@st.cache_resource
def initialize_database():
    init_database()

initialize_database()

# Apply global CSS
st.markdown(get_global_css(), unsafe_allow_html=True)

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None

# Get current page from query params or default to home
query_params = st.query_params

current_page = st.query_params.get("page", "home")

# Create navigation bar
selected_page = create_navbar(current_page)

# Render page content
st.markdown('<div class="content-container">', unsafe_allow_html=True)
render_page_content(selected_page)
st.markdown('</div>', unsafe_allow_html=True)
