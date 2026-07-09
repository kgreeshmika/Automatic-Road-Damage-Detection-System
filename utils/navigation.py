"""
Website-style Navigation Component
"""

import streamlit as st


# ==============================
# Navigation Menus
# ==============================

PUBLIC_MENU = [
    ("🏠 Home", "home"),
    ("📷 Image Detection", "image_detection"),
    ("🗺️ Map View", "map_view"),
    ("📝 Report Damage", "citizen_reporting"),
    ("📂 My Complaints", "my_complaints"),
    ("🔐 Admin Login", "admin_login"),
]

ADMIN_MENU = [
    ("📊 Dashboard", "dashboard"),
    ("🖼️ Detection History", "detection_history"),
    ("📋 Citizen Reports", "citizen_reports"),
    ("✅ Update Status", "update_status"),
    ("🚪 Logout", "logout"),
]

def create_navbar(current_page="Home"):
    """Create top navigation bar"""

    # Initialize session state if not exists
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_role' not in st.session_state:
        st.session_state.user_role = None

    # Check if user is logged in
    is_admin = st.session_state.get('authenticated', False)

    # Navigation items
    nav_items = ADMIN_MENU if is_admin else PUBLIC_MENU

    # Create navbar HTML
    navbar_html = '<div class="top-navbar">'
    navbar_html += '<div class="navbar-brand">🛣️ Road Damage Detection</div>'
    navbar_html += '<div class="navbar-menu">'

    for label, page_id in nav_items:
        active_class = "active" if current_page.lower().replace(" ", "_") == page_id else ""
        navbar_html += f'<a class="nav-link {active_class}" href="?page={page_id}">{label}</a>'

    navbar_html += '</div></div>'

    st.markdown(navbar_html, unsafe_allow_html=True)

    # Handle navigation clicks using query params
    query_params = st.query_params
    if "page" in query_params:
        selected_page = query_params["page"]

        # Handle logout
        if selected_page == "logout":
            st.session_state.clear()
            st.query_params["page"]="home"
            st.rerun()

        return selected_page

    return current_page.lower().replace(" ", "_")

def render_page_content(page_id):
    """Render content based on page selection"""

    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False

    is_admin = st.session_state.get("authenticated", False)

    admin_pages = [
        "dashboard",
        "detection_history",
        "citizen_reports",
        "update_status"
    ]

    if page_id in admin_pages and not is_admin:
        st.warning("🔒 Admin access required.")
        st.query_params["page"] = "admin_login"
        st.stop()

    # Lazy imports
    if page_id == "home":
        from pages_content import home
        home.render()

    elif page_id == "image_detection":
        from pages_content import image_detection
        image_detection.render()

    elif page_id == "map_view":
        from pages_content import map_view
        map_view.render()

    elif page_id == "citizen_reporting":
        from pages_content import citizen_reporting
        citizen_reporting.render()

    elif page_id == "my_complaints":
        from pages_content import my_complaints
        my_complaints.render()

    elif page_id == "admin_login":
        from pages_content import admin_login
        admin_login.render()

    elif page_id == "dashboard":
        from pages_content import dashboard
        dashboard.render()

    elif page_id == "detection_history":
        from pages_content import detection_history
        detection_history.render()

    elif page_id == "citizen_reports":
        from pages_content import citizen_reports_admin
        citizen_reports_admin.render()

    elif page_id == "update_status":
        from pages_content import update_status
        update_status.render()

    else:
        from pages_content import home
        home.render()
    