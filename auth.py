"""
Authentication module for admin access control

ADMIN CREDENTIALS:
- Username: admin
- Password: admin123

HOW IT WORKS:
1. Admin must login to access protected pages
2. Session state stores login status
3. Protected pages check authentication before displaying content
4. Normal users can only access Image Detection and Citizen Reporting
"""

import streamlit as st
import hashlib

# Admin credentials (in production, use environment variables or secure database)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD_HASH = hashlib.sha256("admin123".encode()).hexdigest()

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def check_authentication():
    """Check if user is authenticated as admin"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    return st.session_state.authenticated

def login(username, password):
    """Verify admin credentials and set authentication status"""
    password_hash = hash_password(password)

    if username == ADMIN_USERNAME and password_hash == ADMIN_PASSWORD_HASH:
        st.session_state.authenticated = True
        st.session_state.username = username
        return True
    return False

def logout():
    """Clear authentication status"""
    st.session_state.authenticated = False
    if 'username' in st.session_state:
        del st.session_state.username

def require_authentication(page_name="this page"):
    """
    Decorator/function to protect admin pages
    Call this at the start of admin-only pages
    Returns True if authenticated, False otherwise
    """
    if not check_authentication():
        st.warning(f"🔒 Admin access required to view {page_name}")

        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea22 0%, #764ba222 100%);
                    padding: 30px; border-radius: 15px; margin: 20px 0; text-align: center;">
            <h2>🔐 Admin Login Required</h2>
            <p>Please login with admin credentials to access this page.</p>
        </div>
        """, unsafe_allow_html=True)

        # Login form
        with st.form("login_form"):
            st.markdown("### 👤 Admin Login")

            username = st.text_input("Username", placeholder="Enter admin username")
            password = st.text_input("Password", type="password", placeholder="Enter password")

            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                submit = st.form_submit_button("🔓 Login", use_container_width=True, type="primary")

            if submit:
                if login(username, password):
                    st.success("✅ Login successful! Redirecting...")
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")

        st.info("""
        **Demo Credentials:**
        - Username: `admin`
        - Password: `admin123`

        **Admin Access Includes:**
        - 📊 Dashboard - View analytics and statistics
        - 📜 Detection History - Manage all detections
        - 🗺️ Map View - Geographic visualization
        - 📢 Citizen Reports - Review and manage citizen submissions
        """)

        return False

    return True

def show_logout_button():
    """Display logout button in sidebar for authenticated users"""
    if check_authentication():
        with st.sidebar:
            st.divider()
            st.markdown(f"### 👤 Logged in as: **{st.session_state.get('username', 'Admin')}**")
            if st.button("🚪 Logout", width="stretch"):
                logout()
                st.success("Logged out successfully!")
                st.rerun()
