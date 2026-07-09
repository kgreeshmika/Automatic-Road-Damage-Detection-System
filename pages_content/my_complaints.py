"""
My Complaints Page Content
"""

import streamlit as st
import os
import sys
from pathlib import Path
from PIL import Image

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.database_enhanced import get_reports_by_email, get_complaint_history
from helpers import format_timestamp 
from components.ui_components import page_header


def render():
    """Render my complaints page"""

    page_header(
    "My Complaints",
    "Track the status of your submitted road damage reports"
)

    st.markdown("<br>", unsafe_allow_html=True)

    # Email input
    st.markdown("""
                <div class="search-panel">
                """, unsafe_allow_html=True)
    st.markdown("""
                <h3>📧 Track Your Complaint</h3>
                <p class="search-subtitle">
                Enter the email address you used while submitting the complaint.
                </p>
            """, unsafe_allow_html=True)

    email_col1, email_col2 = st.columns([3, 1])

    with email_col1:
        user_email = st.text_input(
            "Email Address",
            placeholder="your.email@example.com",
            label_visibility="collapsed"
        )

    with email_col2:
        search_button = st.button("🔍 Search Complaints", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    if search_button and user_email:
        # Fetch complaints
        complaints = get_reports_by_email(user_email)

        if complaints:
            st.success(f"✅ Found {len(complaints)} complaint(s)")

            st.markdown("<br>", unsafe_allow_html=True)

            # Statistics
            stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)

            pending_count = len([c for c in complaints if c[7] == 'Pending'])
            in_progress_count = len([c for c in complaints if c[7] == 'In Progress'])
            resolved_count = len([c for c in complaints if c[7] == 'Resolved'])

            with stat_col1:
                st.markdown(f"""
                    <div class="stats-card">
                        <div class="stats-icon">📋</div>
                        <div class="stats-title">Total Reports</div>
                        <div class="stats-number">{len(complaints)}</div>
                    </div>
                    """, unsafe_allow_html=True)

            with stat_col2:
                st.markdown(f"""
                    <div class="stats-card">
                        <div class="stats-icon">🟡</div>
                        <div class="stats-title">Pending</div>
                        <div class="stats-number">{pending_count}</div>
                    </div>
                    """, unsafe_allow_html=True)

            with stat_col3:
                st.markdown(f"""
                    <div class="stats-card">
                        <div class="stats-icon">🛠️</div>
                        <div class="stats-title">In Progress</div>
                        <div class="stats-number">{in_progress_count}</div>
                            </div>
                            """, unsafe_allow_html=True)


            with stat_col4:
                st.markdown(f"""
                        <div class="stats-card">
                            <div class="stats-icon">✅</div>
                            <div class="stats-title">Resolved</div>
                            <div class="stats-number">{resolved_count}</div>
                        </div>
                        """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Display complaints
            st.markdown("""
                        <div class="section-title">📂 Complaint History</div>
                        """, unsafe_allow_html=True)

            for complaint in complaints:
                complaint_id = complaint[1]
                reporter_name = complaint[2]
                location = complaint[3]
                description = complaint[4]
                image_path = complaint[5]
                priority = complaint[6]
                status = complaint[7]
                timestamp = complaint[8]

                # Status badge
                status_class = "status-pending" if status == "Pending" else "status-in-progress" if status == "In Progress" else "status-resolved"
                if status == "Pending":
                    status_icon = "🟡"
                elif status == "In Progress":
                    status_icon = "🛠️"
                else:
                    status_icon = "✅"
                with st.expander(f"{status_icon} {location[:40]}", expanded=False):
                    complaint_col1, complaint_col2 = st.columns([2, 1])

                    with complaint_col1:
                        st.markdown(f"""
                            <div class="glass-card">
                                <h3>📋 Complaint Details</h3><hr>
                                <p>🆔 <strong>Complaint ID</strong><br><code>{complaint_id}</code></p>
                                <p>👤 <strong>Reporter</strong><br>{reporter_name}</p>
                                <p>📍 <strong>Location</strong><br>{location}</p>
                                <p>🚨 <strong>Priority</strong><br>{priority}</p>
                                <p>📌 <strong>Status</strong><br><span class="status-badge {status_class}">{status}</span></p>
                                <p>📅 <strong>Submitted On</strong><br>{format_timestamp(timestamp)}</p><hr>
                                <h4>📝 Description</h4><p>{description if description else 'No description provided'}</p>
                            </div>
                            """, unsafe_allow_html=True)

                        # Status history
                        history = get_complaint_history(complaint_id)
                        if history:
                            st.markdown("#### Status History")
                            for h in history:
                                old_status, new_status, updated_by, notes, h_timestamp = h
                                old_class = "status-pending" if old_status == "Pending" else "status-in-progress" if old_status == "In Progress" else "status-resolved"
                                new_class = "status-pending" if new_status == "Pending" else "status-in-progress" if new_status == "In Progress" else "status-resolved"

                                st.markdown(f"""
                                <div class="timeline-card">
                                    <strong>{format_timestamp(h_timestamp)}</strong><br>
                                    <span class="status-badge {old_class}">{old_status}</span> →
                                    <span class="status-badge {new_class}">{new_status}</span><br>
                                    {f'<em>{notes}</em>' if notes else ''}
                                </div>
                                """, unsafe_allow_html=True)

                    with complaint_col2:
                        # Display image
                        st.markdown("""
                                <div class="image-card-title">
                                    🖼️ Uploaded Damage Image
                                </div>
                                """, unsafe_allow_html=True)
                        if image_path and os.path.exists(image_path):
                            try:
                                image = Image.open(image_path)
                                st.image(image, use_container_width=True)
                            except Exception as e:
                                st.error("Unable to load image.")
                        else:
                            st.markdown("""
                                    <div class="no-image-card">
                                        📷<h4>No Image Available</h4>
                                        The reporter did not upload an image.
                                    </div>
                                    """, unsafe_allow_html=True)

                        # Status meaning
                        st.markdown("""<div class="image-card-title">
                            📌 Current Status
                        </div>
                        """, unsafe_allow_html=True)
                        if status == "Pending":
                            st.markdown("""    
                                    <div class="status-info warning">
                                        ⏳ Awaiting municipal review
                                    </div>
                                    """, unsafe_allow_html=True)
                        elif status == "In Progress":
                            st.markdown("""
                                    <div class="status-info progress">
                                        🛠 Repair work ongoing
                                    </div>
                                    """, unsafe_allow_html=True)
                        else:
                            st.markdown("""
                                    <div class="status-info success">
                                        ✅ Road repaired successfully
                                    </div>
                                    """, unsafe_allow_html=True)

        else:
           st.markdown("""
                    <div class="empty-state">
                        📭<h3>No Complaints Found</h3>
                        We couldn't find any reports for this email.
                        Please check the email address or submit a new complaint.
                    </div>
                    """, unsafe_allow_html=True)

    elif search_button and not user_email:
        st.error("❌ Please enter your email address")

    else:
        # Instructions
        st.markdown("""
<div class="glass-card">

<h3>📖 How to Track Your Complaint</h3>

<hr>

<p>1️⃣ Enter the email address you used while submitting your complaint.</p>

<p>2️⃣ Click <b>Search Complaints</b>.</p>

<p>3️⃣ View your complaint details and uploaded image.</p>

<p>4️⃣ Track the current repair status and history.</p>

<hr>

<h3>📌 Status Guide</h3>

<p><span class="status-badge status-pending">Pending</span> Awaiting review.</p>

<p><span class="status-badge status-in-progress">In Progress</span> Repair work has started.</p>

<p><span class="status-badge status-resolved">Resolved</span> Road damage has been fixed.</p>

</div>
""", unsafe_allow_html=True)
