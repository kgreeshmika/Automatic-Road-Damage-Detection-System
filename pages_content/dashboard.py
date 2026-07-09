"""
Admin Dashboard Page Content
"""

import streamlit as st
import plotly.graph_objects as go
from PIL import Image
import os
from utils.database_enhanced import get_statistics, get_all_citizen_reports, get_all_detections,update_complaint_status
from components.ui_components import page_header,metric_card


def render():
    """Render admin dashboard"""
    # Check authentication
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.get('authenticated', False):
        st.warning("🔒 Admin access required. Please login to continue.")
        st.query_params["page"]="admin_login"
        st.stop()
        return
    st.markdown("""
    <style>
    .glass-card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 14px;
    padding: 14px 16px;
    margin-bottom: 10px;
    border: 1px solid rgba(255,255,255,0.12);
    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
    transition: all 0.25s ease-in-out;
    position: relative;
    overflow: hidden;
    }

    .glass-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 18px rgba(102,126,234,0.35);
    border: 1px solid rgba(102,126,234,0.4);
    }

    .status-bar {
    position: absolute;
    left: 0;
    top: 0;
    width: 5px;
    height: 100%;
    border-radius: 14px 0 0 14px;
    }

    .status-pending-bar { background: #ffc107; }
    .status-progress-bar { background: #17a2b8; }
    .status-resolved-bar { background: #28a745; }

    .activity-title {
    font-weight: 600;
    color: white;
    }

    .activity-sub {
    font-size: 12px;
    opacity: 0.8;
    }

    .badge {
    display: inline-block;
    padding: 3px 8px;
    border-radius: 8px;
    font-size: 11px;
    font-weight: 500;
    }
    .badge {
    display: inline-block;
    padding: 3px 8px;
    border-radius: 8px;
    font-size: 11px;
    font-weight: 500;
    }
    @keyframes pulseGlow {
    0% {
        box-shadow: 0 0 0 rgba(102,126,234,0.4);
    }
    50% {
        box-shadow: 0 0 20px rgba(102,126,234,0.8);
    }
    100% {
        box-shadow: 0 0 0 rgba(102,126,234,0.4);
    }
    }

    .live-glow{
    animation:pulseGlow 1.8s infinite;
    }
    .analytics-card{
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(14px);
    border:1px solid rgba(255,255,255,.12);
    border-radius:18px;
    padding:18px;
    transition:.25s;
    margin-top:10px;
    margin-bottom:10px;
    }

    .analytics-card:hover{
    transform:translateY(-3px);
    box-shadow:0 0 20px rgba(102,126,234,.35);
    }
    </style>
    """, unsafe_allow_html=True)

    page_header(
    "Admin Dashboard",
    "Monitor road damage reports, AI detections and municipal activities",
    "📊"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Get statistics
    stats = get_statistics()
    all_reports = get_all_citizen_reports()
    all_detections = get_all_detections()

    # Key metrics
    resolved = stats.get("resolved", 0)
    total_complaints = stats.get("total_complaints", 0)
    total_detections = stats.get("total_detections", 0)
    resolution_rate = (
        (resolved / total_complaints) * 100
        if total_complaints else 0
    )
    total_issues = total_complaints + total_detections
    active_issues = (
        stats.get("pending", 0) +
        stats.get("in_progress", 0)
    )
    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

    with metric_col1:
        st.metric("Total Complaints",stats.get("total_complaints",0),"📋")
    with metric_col2:
        st.metric("Pending",stats.get("pending",0),"🟡")
    with metric_col3:
        st.metric("In Progress",stats.get("in_progress",0),"🛠")
    with metric_col4:
        st.metric("Resolved",stats.get("resolved",0),"✅")

    st.markdown("<br>", unsafe_allow_html=True)

    # Additional metrics
    metric_col5, metric_col6, metric_col7, metric_col8 = st.columns(4)


    with metric_col5:
        st.metric("AI Detections",stats.get("total_detections",0),"🤖")
    with metric_col6:
        st.metric("Resolution Rate",f"{resolution_rate:.1f}%","📈")
    with metric_col7:
        st.metric("Total Issues",total_issues,"🚧")
    with metric_col8:
        st.metric("Active Issues",active_issues,"⚠️")

    st.markdown("<br>", unsafe_allow_html=True)
    
    # CITY ROAD HEALTH INDEX

    st.markdown("""
                <div class="section-title">
                <h2>🌍 City Road Health Index</h2>
                </div>
                """, unsafe_allow_html=True)
    health = 100
    if total_issues > 0:
        health -= active_issues * 4
        health -= stats["total_detections"] * 1.5
    health = max(0, min(100, int(health)))
    risk = 100 - health
    left, right = st.columns([2,1])
    with left:
        st.progress(health / 100)
        if health > 80:
            st.success(f"Excellent ({health}/100)")
        elif health > 60:
                st.info(f"Good ({health}/100)")
        elif health > 40:
                st.warning(f"Needs Maintenance ({health}/100)")
        else:
                st.error(f"Critical ({health}/100)")
    with right:
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk,
            title={"text":"Risk Index"},
            gauge={
            "axis":{"range":[0,100]},
            "bar":{"color":"crimson"},
            "steps":[
                {"range":[0,25],"color":"green"},
                {"range":[25,50],"color":"yellow"},
                {"range":[50,75],"color":"orange"},
                {"range":[75,100],"color":"red"}
                ]
            }
        ))
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            height=300
        )
        st.plotly_chart(fig,use_container_width=True)
        st.markdown("<br>", unsafe_allow_html=True)
    
    # AI MUNICIPALITY SUMMARY
    st.markdown("""
                <div class="section-title">
                <h2>🤖 AI Municipality Summary</h2>
                </div>
                """, unsafe_allow_html=True)
    if resolution_rate > 80:
        summary = (
            " The municipality is efficiently handling reported road issues.<br>"
            " Current maintenance performance is excellent."
        )
    elif resolution_rate > 50:
        summary = (
            " Repair work is progressing well.<br>"
            " Increasing repair teams could improve completion rates."
        )
    else:
        summary = (
            " A significant backlog of road issues exists.<br>"
            "Immediate resource allocation is recommended."
            )
    st.subheader("🧠 AI Recommendation")

    st.info(summary.replace("<br>", "\n"))

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Total Issues", total_issues)
        st.metric("Active Issues", active_issues)

    with c2:
        st.metric("Resolution Rate", f"{resolution_rate:.1f}%")
        st.metric("Road Health", f"{health}/100")

          # VISUAL ANALYTICS

    st.markdown("## 📊 Visual Analytics")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        st.markdown("### 📈 Status Distribution")

        status_labels = ['Pending', 'In Progress', 'Resolved']
        status_values = [
            stats['pending'],
            stats['in_progress'],
            stats['resolved']
        ]
        status_colors = ['#ffc107', '#17a2b8', '#28a745']

        fig_status = go.Figure(data=[
            go.Pie(
                labels=status_labels,
                values=status_values,
                marker=dict(colors=status_colors),
                hole=0.4,
                textinfo="label+percent+value"
            )
        ])

        fig_status.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig_status, use_container_width=True)

    with chart_col2:

        st.markdown("### 🤖 Report Sources")

        source_labels = ["Citizen Reports", "AI Detections"]
        source_values = [
            stats["total_complaints"],
            stats["total_detections"]
        ]

        source_colors = ["#667eea", "#764ba2"]

        fig_source = go.Figure(data=[
            go.Bar(
                x=source_labels,
                y=source_values,
                marker_color=source_colors,
                text=source_values,
                textposition="auto"
            )
        ])

        fig_source.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig_source, use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

        # COMPLAINT PROGRESS

    st.markdown("""
        <div class="section-title">
        <h2>📊 Complaint Progress</h2>
        </div>
        """, unsafe_allow_html=True)

    progress_total = max(total_complaints, 1)

    progress = {
        "Resolved": stats["resolved"],
        "In Progress": stats["in_progress"],
        "Pending": stats["pending"]
    }

    for label, value in progress.items():
        st.write(label)
        st.progress(value / progress_total)
        st.caption(f"{value} complaints")

        # LIVE DASHBOARD

    st.markdown("""
        <div class="section-title">
            <h2>📡 Live Dashboard Status</h2>
        </div>
        """, unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.metric("Today's Reports", len(all_reports[:5]))

    with k2:
        st.metric("Today's AI", len(all_detections[:5]))

    with k3:
        st.metric("Repair Teams", max(1, active_issues // 4))

    with k4:
        st.metric("Alerts", stats["pending"])

    st.markdown("<br>", unsafe_allow_html=True)

        # RECENT ACTIVITY

    st.markdown("## 📰 Recent Activity")

    status_map = {
        "Pending": ("status-pending-bar", "🟡"),
        "In Progress": ("status-progress-bar", "🛠"),
        "Resolved": ("status-resolved-bar", "✅")
        }

    activity_col1, activity_col2 = st.columns(2)

    with activity_col1:

        st.subheader("📋 Recent Citizen Reports")

        recent_reports = all_reports[:5]

        if recent_reports:

            for i, report in enumerate(recent_reports):

                complaint_id = report[1]
                location = report[5]
                status = report[11]
                timestamp = report[12]

                with st.container():

                    if i == 0:
                        st.success("🆕 New Report")

                    st.write(f"**Complaint ID:** {complaint_id}")
                    st.write(f"**Location:** {location}")
                    st.write(f"**Status:** {status}")
                    st.caption(f"Reported on: {timestamp}")
                    if f"show_{complaint_id}" not in st.session_state:
                        st.session_state[f"show_{complaint_id}"] = False
                    if st.button("👁 Review Complaint",key=f"review_{complaint_id}"):
                        st.session_state[f"show_{complaint_id}"] = \
                            not st.session_state[f"show_{complaint_id}"]
                    
                     # REVIEW COMPLAINT PANEL

                    if st.session_state[f"show_{complaint_id}"]:

                        if report:

                            st.markdown("---")
                            st.markdown("""
    <div class="analytics-card">
        <h3>📝 Review Complaint</h3>
    """, unsafe_allow_html=True)
                            left, right = st.columns([2,1])
                            with left:

                                st.markdown("### 📋 Complaint Information")
                                st.write(f"**Complaint ID:** {report[1]}")
                                st.write(f"**Citizen:** {report[2]}")
                                st.write(f"**Email:** {report[3]}")
                                st.write(f"**Phone:** {report[4]}")

                                st.write(f"**Location:** {report[5]}")

                                if report[6] and report[7]:
                                    st.write(f"**Coordinates:** {report[6]:.6f}, {report[7]:.6f}")

                                st.write("**Description:**")
                                st.info(report[8] if report[8] else "No description")

                                st.write(f"**Priority:** {report[10]}")

                                st.write(f"**Current Status:** {report[11]}")
            
                            with right:

                                st.markdown("### 📷 Uploaded Image")

                                if report[9] and os.path.exists(report[9]):

                                    try:

                                        image = Image.open(report[9])

                                        st.image(image, use_container_width=True)

                                    except:

                                        st.warning("Unable to load image.")

                                else:

                                    st.info("No image uploaded.")
            
                                st.markdown("### 🔄 Update Complaint Status")

                                status_options = ["Pending","In Progress","Resolved"]

                                current_status = report[11]

                                if current_status not in status_options:
                                    current_status = "Pending"

                                new_status = st.selectbox("Status",status_options,index=status_options.index(current_status),key="review_status")

                                if st.button("💾 Save Changes",type="primary",use_container_width=True):

                                    update_complaint_status(report[1],new_status,updated_by="Admin")

                                    st.success("✅ Complaint status updated successfully!")

                                    st.session_state[f"show_{complaint_id}"] = False

                                    st.rerun()
                
                                if st.button("❌ Close Review",use_container_width=True):

                                    st.session_state[f"show_{complaint_id}"] = False

                                    st.rerun()
                                st.markdown("</div>", unsafe_allow_html=True)
        else:  
            st.info("No recent reports.")

    with activity_col2:

        st.subheader("🤖 Recent AI Detections")

        recent_detections = all_detections[:5]

        if recent_detections:

            for i, detection in enumerate(recent_detections):

                det_id = detection[0]
                potholes = detection[3]
                severity = detection[4]
                timestamp = detection[6]

                with st.container():

                    if i == 0:
                        st.success("🆕 Latest Detection")

                    st.write(f"**Detection ID:** {det_id}")
                    st.write(f"**Potholes:** {potholes}")
                    st.write(f"**Severity:** {severity}")
                    st.caption(f"Detected on: {timestamp}")

        else:
            st.info("No recent detections.")


        # AI PRIORITY ALERTS

    critical = [
        d for d in all_detections[:10]
        if d[4] in ["Severe", "Critical"]
    ]

    if critical:

        st.markdown("""
        <div class="section-title">
        <h2>🚨 AI Priority Alerts</h2>
        </div>
        """, unsafe_allow_html=True)

        for item in critical[:5]:
            st.error(
                f"Detection #{item[0]}\n\n"
                f"Severity: {item[4]}\n\n"
                f"Potholes: {item[3]}"
            )


    