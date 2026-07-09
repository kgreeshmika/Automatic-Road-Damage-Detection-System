"""
Admin Login Page Content
"""

import streamlit as st
from utils.auth_secure import login

def render():
    """Render admin login page"""

    # Initialize session state if not exists
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_role' not in st.session_state:
        st.session_state.user_role = None

    st.markdown("""
    <div class="card">
        <h2 style="text-align: center;">Admin Login</h2>
        <p style="text-align: center; font-size: 1.1rem; color: #555;">
            Secure access to administrative features
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Check if already logged in
    if st.session_state.get('authenticated', False):
        st.success("✅ You are already logged in!")
        st.info("Use the navigation menu above to access admin features.")

        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("Go to Dashboard", width="stretch", type="primary"):
                st.query_params["page"]="dashboard"
                st.rerun()
        return

    # Login form
    with st.container(border=True):

        st.markdown("""
            <div class="card" style="padding:16px;">
                <h3 style="margin:0;">
                 🔐 Login Credentials
                </h3>
            </div>
            """, unsafe_allow_html=True)

        with st.form("admin_login_form"):

            username = st.text_input("Username",placeholder="Enter your username")

            password = st.text_input("Password",type="password",placeholder="Enter your password")

            submit = st.form_submit_button("🔓 Login",use_container_width=True,type="primary")

    if submit:
        if not username or not password:
            st.error("❌ Please enter both username and password")
        else:
            with st.spinner("🔄 Authenticating..."):
                if login(username, password):
                    st.success("✅ Login successful!")
                    st.balloons()
                    # Force session state to persist
                    st.session_state.authenticated = True
                    st.session_state.user_role = 'admin'
                    st.query_params["page"]="dashboard"
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")


    st.markdown("<br>", unsafe_allow_html=True)

    # Information
    st.markdown("""
    <div class="card">
        <h4>Admin Panel Features:</h4>
        <ul style="line-height: 2;">
            <li><strong>Dashboard</strong> - View statistics and analytics</li>
            <li><strong>Detection History</strong> - Manage AI detection records</li>
            <li><strong>Citizen Reports</strong> - Review and manage complaints</li>
            <li><strong>Update Status</strong> - Change complaint status</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
