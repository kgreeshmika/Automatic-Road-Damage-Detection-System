"""
Update Status Page Content
"""

import streamlit as st
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.database_enhanced import get_all_citizen_reports, update_complaint_status, get_complaint_history
from helpers import format_timestamp

def render():
    """Render update status page"""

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
        <h2>Update Complaint Status</h2>
        <p style="font-size: 1.1rem; color: #555;">
            Quickly update the status of citizen complaints
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Search section
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("### Search Complaint")

    search_col1, search_col2 = st.columns([3, 1])

    with search_col1:
        complaint_id_search = st.text_input(
            "Enter Complaint ID",
            placeholder="e.g., CMP-20260321-XXXX",
            label_visibility="collapsed"
        )

    with search_col2:
        search_button = st.button("🔍 Search", type="primary", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Handle search
    if search_button and complaint_id_search:
        reports = get_all_citizen_reports()
        matching_report = None

        for report in reports:
            if report[1] == complaint_id_search:
                matching_report = report
                break

        if matching_report:
            report_id = matching_report[0]
            complaint_id = matching_report[1]
            reporter_name = matching_report[2]
            reporter_email = matching_report[3]
            location = matching_report[5]
            description = matching_report[8]
            priority = matching_report[10]
            current_status = matching_report[11]
            timestamp = matching_report[12]

            st.success(f"✅ Found complaint: {complaint_id}")

            st.markdown("<br>", unsafe_allow_html=True)

            # Display complaint details
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### Complaint Details")

            detail_col1, detail_col2 = st.columns(2)

            with detail_col1:
                st.markdown(f"""
                <p><strong>Complaint ID:</strong> <code>{complaint_id}</code></p>
                <p><strong>Reporter:</strong> {reporter_name}</p>
                <p><strong>Email:</strong> {reporter_email}</p>
                <p><strong>Location:</strong> {location}</p>
                """, unsafe_allow_html=True)

            with detail_col2:
                status_class = "status-pending" if current_status == "Pending" else "status-in-progress" if current_status == "In Progress" else "status-resolved"
                priority_color = "#dc3545" if priority in ["High", "Emergency"] else "#ffc107" if priority == "Medium" else "#28a745"

                st.markdown(f"""
                <p><strong>Priority:</strong> <span style="background: {priority_color}; color: white; padding: 0.3rem 0.8rem; border-radius: 12px; font-weight: bold;">{priority}</span></p>
                <p><strong>Current Status:</strong> <span class="status-badge {status_class}">{current_status}</span></p>
                <p><strong>Submitted:</strong> {format_timestamp(timestamp)}</p>
                """, unsafe_allow_html=True)

            if description:
                st.markdown(f"""
                <hr>
                <h4>Description</h4>
                <p>{description}</p>
                """, unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Update status form
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("### Update Status")

            with st.form(f"update_status_form_{report_id}"):
                form_col1, form_col2 = st.columns(2)

                with form_col1:
                    new_status = st.selectbox(
                        "New Status",
                        ["Pending", "In Progress", "Resolved"],
                        index=["Pending", "In Progress", "Resolved"].index(current_status)
                    )

                with form_col2:
                    admin_name = st.text_input(
                        "Your Name",
                        value=st.session_state.get('username', 'Admin')
                    )

                status_notes = st.text_area(
                    "Notes (optional)",
                    placeholder="Add notes about this status change, actions taken, or next steps...",
                    height=100
                )

                submit_update = st.form_submit_button("💾 Update Status", type="primary", use_container_width=True)

            if submit_update:
                if new_status != current_status:
                    if update_complaint_status(complaint_id, new_status, admin_name, status_notes):
                        st.success(f"✅ Status updated from **{current_status}** to **{new_status}**")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("❌ Failed to update status. Please try again.")
                else:
                    st.warning("⚠️ New status is the same as current status")

            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Status history
            history = get_complaint_history(complaint_id)
            if history:
                st.markdown('<div class="card">', unsafe_allow_html=True)
                st.markdown("### Status History")

                for h in history:
                    old_status, new_status_h, updated_by, notes, h_timestamp = h
                    old_class = "status-pending" if old_status == "Pending" else "status-in-progress" if old_status == "In Progress" else "status-resolved"
                    new_class = "status-pending" if new_status_h == "Pending" else "status-in-progress" if new_status_h == "In Progress" else "status-resolved"

                    st.markdown(f"""
                    <div style="background: #f8f9fa; padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border-left: 4px solid #667eea;">
                        <strong>{format_timestamp(h_timestamp)}</strong><br>
                        <span class="status-badge {old_class}">{old_status}</span> →
                        <span class="status-badge {new_class}">{new_status_h}</span><br>
                        <small style="color: #666;">Updated by: {updated_by}</small><br>
                        {f'<p style="margin-top: 0.5rem; font-style: italic;">{notes}</p>' if notes else ''}
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown('</div>', unsafe_allow_html=True)

        else:
            st.error(f"❌ No complaint found with ID: {complaint_id_search}")
            st.info("""
            **Tips:**
            - Check the complaint ID spelling
            - Ensure you're using the correct format (e.g., CMP-20260321-XXXX)
            - Verify the complaint exists in the system
            """)

    elif search_button and not complaint_id_search:
        st.error("❌ Please enter a complaint ID")

    else:
        # Show pending complaints
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Pending Complaints")

        reports = get_all_citizen_reports()
        pending_reports = [r for r in reports if r[11] == "Pending"]

        if pending_reports:
            st.markdown(f"**{len(pending_reports)} complaint(s) awaiting review**")

            for report in pending_reports[:10]:
                complaint_id = report[1]
                location = report[5]
                priority = report[10]
                timestamp = report[12]

                priority_color = "#dc3545" if priority in ["High", "Emergency"] else "#ffc107" if priority == "Medium" else "#28a745"

                st.markdown(f"""
                <div style="background: white; padding: 1rem; border-radius: 8px; margin: 0.5rem 0; border-left: 4px solid #ffc107;">
                    <strong>{complaint_id}</strong><br>
                    <small>{location[:60]}...</small><br>
                    <span style="background: {priority_color}; color: white; padding: 0.2rem 0.6rem; border-radius: 8px; font-size: 0.85rem;">{priority}</span>
                    <small style="color: #999;"> • {format_timestamp(timestamp)}</small>
                </div>
                """, unsafe_allow_html=True)

            if len(pending_reports) > 10:
                st.info(f"Showing 10 of {len(pending_reports)} pending complaints")

        else:
            st.success("✅ No pending complaints!")

        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Instructions
        st.markdown("""
        <div class="card">
            <h4>How to Update Status:</h4>
            <ol style="line-height: 2;">
                <li>Enter the complaint ID in the search box above</li>
                <li>Click "Search" to find the complaint</li>
                <li>Review the complaint details</li>
                <li>Select the new status and add notes</li>
                <li>Click "Update Status" to save changes</li>
            </ol>
            <h4 style="margin-top: 1.5rem;">Status Workflow:</h4>
            <ul style="line-height: 2;">
                <li><span class="status-badge status-pending">Pending</span> → Initial state when complaint is submitted</li>
                <li><span class="status-badge status-in-progress">In Progress</span> → Work has started on the issue</li>
                <li><span class="status-badge status-resolved">Resolved</span> → Issue has been fixed</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
