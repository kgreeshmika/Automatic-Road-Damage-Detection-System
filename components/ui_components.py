"""
Reusable UI components for the Road Damage Detection System
"""

import streamlit as st
from pathlib import Path


def load_custom_css():
    """Load custom CSS styling"""
    css_file = Path(__file__).parent.parent / "styles" / "custom.css"

    if css_file.exists():
        with open(css_file, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def severity_badge(severity):
    """Display a styled severity badge"""

    colors = {
        "None": "#28a745",
        "Minor": "#ffc107",
        "Moderate": "#fd7e14",
        "Severe": "#dc3545",
        "Critical": "#6f42c1"
    }

    color = colors.get(severity, "#6c757d")
    text_color = "#000" if severity == "Minor" else "#fff"

    return f"""
    <div style="
        display:inline-block;
        background:{color};
        color:{text_color};
        padding:8px 16px;
        border-radius:20px;
        font-weight:bold;
        font-size:14px;
        text-transform:uppercase;
        box-shadow:0 2px 4px rgba(0,0,0,.2);
    ">
        {severity}
    </div>
    """


def status_badge(status):
    """Display a styled status badge"""

    colors = {
        "Pending": "#ffc107",
        "Under Inspection": "#17a2b8",
        "Repair in Progress": "#fd7e14",
        "Resolved": "#28a745",
        "In Progress": "#17a2b8"
    }

    color = colors.get(status, "#6c757d")
    text_color = "#000" if status == "Pending" else "#fff"

    return f"""
    <div style="
        display:inline-block;
        background:{color};
        color:{text_color};
        padding:6px 14px;
        border-radius:16px;
        font-weight:600;
        font-size:13px;
    ">
        {status}
    </div>
    """

def metric_card(title, value, icon="📊", delta=None):
    """Display metric card"""

    delta_html = ""
    if delta is not None:
        delta_html = f"""
        <div style="
            margin-top:10px;
            color:#c084fc;
            font-size:13px;
            font-weight:600;
        ">
            {delta}
        </div>
        """

    html = f"""
<div style="
background:linear-gradient(160deg,#1e293b,#0f172a);
border:1px solid rgba(168,85,247,.2);
border-radius:20px;
padding:20px;
text-align:center;
color:white;
box-shadow:0 10px 25px rgba(0,0,0,.3);
margin-bottom:15px;
">

<div style="font-size:40px;">
{icon}
</div>

<div style="
margin-top:12px;
font-size:15px;
font-weight:600;
color:#cbd5e1;
">
{title}
</div>

<div style="
margin-top:8px;
font-size:30px;
font-weight:800;
color:white;
">
{value}
</div>

{delta_html}

</div>
"""

    st.markdown(html, unsafe_allow_html=True)

def info_card(title, content, icon="ℹ️"):
    """Information Card"""

    return f"""
    <div style="
        background:white;
        border-left:5px solid #667eea;
        border-radius:10px;
        padding:20px;
        margin:10px 0;
        box-shadow:0 4px 6px rgba(0,0,0,.1);">

        <div style="display:flex;align-items:center;margin-bottom:10px;">
            <span style="font-size:24px;margin-right:10px;">{icon}</span>
            <h3 style="margin:0;color:#2c3e50;">{title}</h3>
        </div>

        <div style="color:#555;line-height:1.6;">
            {content}
        </div>

    </div>
    """


def loading_spinner(text="Processing..."):
    return st.spinner(text)


def success_message(message):
    st.success(f"✅ {message}")
    st.balloons()


def warning_message(message):
    st.warning(f"⚠️ {message}")


def error_message(message):
    st.error(f"❌ {message}")


def page_header(title, subtitle="", icon="🛣️"):
    """Page Header"""

    st.markdown(
        f"""
        <div class="hero">
            <div style="font-size:60px;">{icon}</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def image_comparison(
    original_img,
    detected_img,
    original_label="Original",
    detected_label="Detected"
):
    """Side-by-side image comparison"""

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"### {original_label}")
        st.image(original_img,use_container_width=True)

    with col2:
        st.markdown(f"### {detected_label}")
        st.image(detected_img,use_container_width=True)


def footer():
    """Footer"""

    st.markdown("---")

    st.markdown(
        """
        <div style="text-align:center;color:#666;padding:20px;">
            <p>🛣️ AI Powered Road Damage Detection System</p>
            <p style="font-size:12px;">
                Built with Streamlit & YOLOv8 | MCA Final Year Project
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )