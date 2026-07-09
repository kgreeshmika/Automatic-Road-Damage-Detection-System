"""
Enhanced authentication module with secure credential management
"""

import streamlit as st
import hashlib
import os
from pathlib import Path

# Load credentials from environment variables or config file
def get_admin_credentials():
    """Get admin credentials from environment variables"""
    username = os.getenv('ADMIN_USERNAME', 'admin')
    password = os.getenv('ADMIN_PASSWORD', 'admin123')
    return username, password

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def check_authentication():
    """Check if user is authenticated as admin"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_role' not in st.session_state:
        st.session_state.user_role = None
    return st.session_state.authenticated

def login(username, password):
    """Verify admin credentials and set authentication status"""
    admin_username, admin_password = get_admin_credentials()
    password_hash = hash_password(password)
    expected_hash = hash_password(admin_password)

    if username == admin_username and password_hash == expected_hash:
        st.session_state.authenticated = True
        st.session_state.user_role = 'admin'
        st.session_state.username = username
        return True
    return False

def logout():
    """Clear authentication status"""
    st.session_state.authenticated = False
    st.session_state.user_role = None
    if 'username' in st.session_state:
        del st.session_state.username

def is_admin():
    """Check if current user is admin"""
    return st.session_state.get('user_role') == 'admin'

def require_admin():
    """Redirect to login if not authenticated as admin"""
    if not check_authentication() or not is_admin():
        st.warning("🔒 Admin access required. Please login to continue.")
        st.info("This page is restricted to administrators only.")
        st.stop()
