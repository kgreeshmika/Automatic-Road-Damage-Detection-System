"""
Citizen Reports Admin Page Content
"""

import streamlit as st
import os
import sys
from pathlib import Path
from PIL import Image

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.database_enhanced import get_all_citizen_reports, update_complaint_status, delete_citizen_report, get_complaint_history
from helpers import format_timestamp

def render():
    """Render citizen reports admin page"""

    # Check authentication
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.get('authenticated', False):
        st.warning("🔒 Admin access required. Please login to continue.")
        st.query_params["page"]="admin_login"
        st.stop()
        return

    st.markdown("""
    <div class="card">
        <h2>Citizen Reports Management</h2>
        <p style="font-size: 1.1rem; color: #555;">
            Review and manage all citizen-submitted road damage complaints
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Fetch all reports
    reports = get_all_citizen_reports()

    if reports:
        # Statistics
        stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)

        pending_count = len([r for r in reports if r[11] == 'Pending'])
        in_progress_count = len([r for r in reports if r[11] == 'In Progress'])
        resolved_count = len([r for r in reports if r[11] == 'Resolved'])
        high_priority = len([r for r in reports if r[10] == 'High' or r[10] == 'Emergency'])

        with stat_col1:
            st.markdown(f"""
            <div class="dashboard-card">
                <p>Total Reports</p>
                <h3>{len(reports)}</h3>
            </div>
            """, unsafe_allow_html=True)

        with stat_col2:
            st.markdown(f"""
            <div class="dashboard-card" style="background: linear-gradient(135deg, #ffc107 0%, #ff9800 100%);">
                <p>Pending</p>
                <h3>{pending_count}</h3>
            </div>
            """, unsafe_allow_html=True)

        with stat_col3:
            st.markdown(f"""
            <div class="dashboard-card" style="background: linear-gradient(135deg, #17a2b8 0%, #138496 100%);">
                <p>In Progress</p>
                <h3>{in_progress_count}</h3>
            </div>
            """, unsafe_allow_html=True)

        with stat_col4:
            st.markdown(f"""
            <div class="dashboard-card" style="background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);">
                <p>High Priority</p>
                <h3>{high_priority}</h3>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Filters
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Filters")

        filter_col1, filter_col2, filter_col3 = st.columns(3)

        with filter_col1:
            status_filter = st.multiselect(
                "Status",
                ["Pending", "In Progress", "Resolved"],
                default=["Pending", "In Progress"]
            )

        with filter_col2:
            priority_filter = st.multiselect(
                "Priority",
                ["Low", "Medium", "High", "Emergency"],
                default=["Low", "Medium", "High", "Emergency"]
            )

        with filter_col3:
            sort_by = st.selectbox(
                "Sort By",
                ["Newest First", "Oldest First", "Priority", "Status"]
            )

        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Filter reports
        filtered_reports = [
            r for r in reports
            if r[11] in status_filter and r[10] in priority_filter
        ]

        # Sort reports
        if sort_by == "Newest First":
            filtered_reports = sorted(filtered_reports, key=lambda x: x[12], reverse=True)
        elif sort_by == "Oldest First":
            filtered_reports = sorted(filtered_reports, key=lambda x: x[12])
        elif sort_by == "Priority":
            priority_order = {"Emergency": 4, "High": 3, "Medium": 2, "Low": 1}
            filtered_reports = sorted(filtered_reports, key=lambda x: priority_order.get(x[10], 0), reverse=True)
        elif sort_by == "Status":
            status_order = {"Pending": 1, "In Progress": 2, "Resolved": 3}
            filtered_reports = sorted(filtered_reports, key=lambda x: status_order.get(x[11], 0))

        # Display reports
        st.markdown(f"### Complaint Records ({len(filtered_reports)})")

        for report in filtered_reports:
            report_id = report[0]
            complaint_id = report[1]
            reporter_name = report[2]
            reporter_email = report[3]
            reporter_phone = report[4]
            location = report[5]
            latitude = report[6]
            longitude = report[7]
            description = report[8]
            image_path = report[9]
            priority = report[10]
            status = report[11]
            timestamp = report[12]

            # Status badge
            status_class = "status-pending" if status == "Pending" else "status-in-progress" if status == "In Progress" else "status-resolved"

            # Priority badge
            priority_color = "#dc3545" if priority in ["High", "Emergency"] else "#ffc107" if priority == "Medium" else "#28a745"

            with st.expander(f"🆔 {complaint_id} - {location[:50]}... - {priority} Priority", expanded=False):
                report_col1, report_col2 = st.columns([2, 1])

                with report_col1:
                    st.markdown(f"""
                    <div class="card">
                        <p><strong>Complaint ID:</strong> <code>{complaint_id}</code></p>
                        <p><strong>Reporter:</strong> {reporter_name}</p>
                        <p><strong>Email:</strong> {reporter_email}</p>
                        {f'<p><strong>Phone:</strong> {reporter_phone}</p>' if reporter_phone else ''}
                        <p><strong>Location:</strong> {location}</p>
                        {f'<p><strong>Coordinates:</strong> {latitude:.6f}, {longitude:.6f}</p>' if latitude and longitude else ''}
                        <p><strong>Priority:</strong> <span style="background: {priority_color}; color: white; padding: 0.3rem 0.8rem; border-radius: 12px; font-weight: bold;">{priority}</span></p>
                        <p><strong>Status:</strong> <span class="status-badge {status_class}">{status}</span></p>
                        <p><strong>Submitted:</strong> {format_timestamp(timestamp)}</p>
                        <hr>
                        <h4>Description</h4>
                        <p>{description if description else 'No description provided'}</p>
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
                            <div style="background: #f8f9fa; padding: 0.8rem; border-radius: 8px; margin: 0.5rem 0;">
                                <strong>{format_timestamp(h_timestamp)}</strong><br>
                                <span class="status-badge {old_class}">{old_status}</span> →
                                <span class="status-badge {new_class}">{new_status}</span><br>
                                <small>Updated by: {updated_by}</small><br>
                                {f'<em>{notes}</em>' if notes else ''}
                            </div>
                            """, unsafe_allow_html=True)

                    # Display image
                    if image_path and os.path.exists(image_path):
                        st.markdown("#### Uploaded Image")
                        try:
                            image = Image.open(image_path)
                            st.image(image,use_container_width=True)
                        except Exception as e:
                            st.error("Error loading image")
                    else:
                        st.info("📷 No image available")

                with report_col2:
                    st.markdown("#### Quick Actions")

                    # Update status
                    new_status = st.selectbox(
                        "Change Status",
                        ["Pending", "In Progress", "Resolved"],
                        index=["Pending", "In Progress", "Resolved"].index(status),
                        key=f"status_{report_id}"
                    )

                    status_notes = st.text_area(
                        "Notes (optional)",
                        placeholder="Add notes about this status change...",
                        key=f"notes_{report_id}",
                        height=80
                    )

                    if st.button(f"💾 Update Status", key=f"update_{report_id}", type="primary", width="stretch"):
                        if new_status != status:
                            admin_name = st.session_state.get('username', 'Admin')
                            if update_complaint_status(complaint_id, new_status, admin_name, status_notes):
                                st.success(f"✅ Status updated to {new_status}")
                                st.rerun()
                            else:
                                st.error("❌ Failed to update status")
                        else:
                            st.info("ℹ️ Status unchanged")

                    st.markdown("<br>", unsafe_allow_html=True)

                    # Delete button
                    if st.button(f"🗑️ Delete Report", key=f"delete_{report_id}", type="secondary", width="stretch"):
                        if delete_citizen_report(report_id):
                            st.success(f"✅ Report deleted")
                            st.rerun()
                        else:
                            st.error("❌ Failed to delete report")

                    st.markdown("<br>", unsafe_allow_html=True)

                    # Priority info
                    st.markdown("#### Priority Info")
                    if priority == "Emergency":
                        st.error("🚨 Immediate action required!")
                    elif priority == "High":
                        st.warning("⚠️ High priority issue")
                    elif priority == "Medium":
                        st.info("ℹ️ Moderate priority")
                    else:
                        st.info("ℹ️ Low priority")

                    # Map location
                    if latitude and longitude:
                        st.markdown("#### Map Location")
                        st.map(data=[[latitude, longitude]], zoom=15)

    else:
        st.info("""
        📭 **No Citizen Reports**

        Citizen reports will appear here after:
        - Citizens submit complaints through the reporting form
        - Reports are saved to the database
        """)
