"""
Citizen Reporting Page Content
"""

import streamlit as st
import sys
from pathlib import Path
from PIL import Image

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from utils.database_enhanced import save_citizen_report
from helpers import save_image, UPLOAD_DIR
from components.ui_components import page_header


def render():
    """Render citizen reporting page"""

    st.markdown("""
    <div class="card">
        <h2>Report Road Damage</h2>
        <p style="font-size: 1.1rem; color: #555;">
            Help improve road safety by reporting damage in your area
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ---------------- FORM ----------------
    with st.form("citizen_report_form", clear_on_submit=True):

        with st.container(border=True):
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("""
                            <div class="card" style="padding:16px;">
                                <h3 style="margin:0;">
                                 👤 Personal Information
                                </h3>
                            </div>
                        """, unsafe_allow_html=True)

                reporter_name = st.text_input("Your Name *",placeholder="Enter your full name")

                reporter_email = st.text_input("Email Address *",placeholder="your.email@example.com",help="Required to track your complaints")

                reporter_phone = st.text_input("Phone Number",placeholder="+91 XXXXX XXXXX")

                priority = st.selectbox("Priority Level",["Low", "Medium", "High", "Emergency"],index=1)

            with col2:
                st.markdown("📍 Location")

                location_address = st.text_area("Location Address *",placeholder="Street, Area, Landmark...",height=120)

                lat_col, lon_col = st.columns(2)

                with lat_col:
                    latitude = st.number_input("Latitude",value=0.0,format="%.6f")

                with lon_col:
                    longitude = st.number_input("Longitude",value=0.0,format="%.6f")


        # ---------------- IMAGE UPLOAD ----------------
        with st.container(border=True):  
            st.markdown("""
                        <div class="card" style="padding:16px;">
                            <h3 style="text-align:center;margin:0;">
                                📷 Upload Road Damage Image
                            </h3>
                        </div>
                        """, unsafe_allow_html=True)
            st.markdown("""<p style="text-align:center;color:#cbd5e1;margin-top:15px;">
                    Upload a clear image of the damaged road or pothole.
                </p>
                """, unsafe_allow_html=True)

            uploaded_image = st.file_uploader(
                "",
                type=["jpg", "jpeg", "png"]
                )

            if uploaded_image:
                if uploaded_image.size > 5 * 1024 * 1024:
                    st.warning("⚠️ Image is very large (>5MB). Consider compressing it.")

                file_size = uploaded_image.size / 1024
                st.success("✅ Image uploaded successfully!")

                col1, col2 = st.columns([1.3, 1])

                with col1:
                    st.image(uploaded_image, use_container_width=True)

                with col2:
                    st.markdown("### Image Details")
                    st.markdown(f"""
                    **Filename:** {uploaded_image.name}  
                    **Format:** {uploaded_image.type}  
                    **Size:** {file_size:.1f} KB
                    """)


        # ---------------- DESCRIPTION ----------------
        with st.container(border=True):
            st.markdown("""
                    <div class="card" style="padding:16px;">
                        <h3 style="margin:0;">
                            💬 Describe the Damage
                        </h3>
                    </div>
                    """, unsafe_allow_html=True)
            
            description = st.text_area("Describe the damage",placeholder="Describe pothole size, depth, traffic impact...",height=120)


        # ---------------- SUBMIT ----------------
        submitted = st.form_submit_button(
            "📤 Submit Report",
            use_container_width=True,
            type="primary"
        )

    # ================= VALIDATION =================
    def validate_form():
        if not reporter_name:
            st.error("❌ Name is required")
            return False
        if not reporter_email:
            st.error("❌ Email is required")
            return False
        if not location_address:
            st.error("❌ Location is required")
            return False
        if not uploaded_image:
            st.error("❌ Please upload an image")
            return False
        return True

    # ================= SUBMISSION HANDLER =================
    if submitted:

        if validate_form():

            image = Image.open(uploaded_image)
            image_path = save_image(image, UPLOAD_DIR, "citizen_report")

            complaint_id = save_citizen_report(
                reporter_name=reporter_name,
                reporter_email=reporter_email,
                reporter_phone=reporter_phone,
                location_address=location_address,
                description=description,
                image_path=image_path,
                latitude=latitude if latitude != 0.0 else None,
                longitude=longitude if longitude != 0.0 else None,
                priority=priority
            )

            st.success(f"Report submitted successfully! ID: {complaint_id}")
            st.balloons()

            with st.container(border=True):

                st.markdown(
                    "<div style='text-align:center; font-size:65px;'>🎉</div>",
                    unsafe_allow_html=True
                    )

                st.markdown(
                    "<h2 style='text-align:center;'>Report Submitted Successfully</h2>",
                    unsafe_allow_html=True
                    )

                st.markdown(
                    "<h3 style='text-align:center; color:#8B5CF6;'>Complaint ID</h3>",
                    unsafe_allow_html=True
                    )

                st.code(complaint_id)

                st.markdown(
                    "<h4 style='text-align:center;'>Status</h4>",
                    unsafe_allow_html=True
                    )

                st.success("Pending Review")          
                

            st.markdown("### 📋 What happens next?")
            st.markdown("""
            ✅ Stored safely  
            ✅ Authorities will review  
            ✅ Status will update  
            ✅ Track in My Complaints  
            """)

            st.info(
    "📂 You can track your complaint anytime by opening the **My Complaints** page from the navigation bar and entering the email address you used while submitting the report."
)

    # ---------------- GUIDELINES ----------------
    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <h3>Reporting Guidelines</h3>
    </div>
    """, unsafe_allow_html=True)

    guide_col1, guide_col2 = st.columns(2)

    with guide_col1:
        st.markdown("""
        <div class="card">
            <h4>What to Report:</h4>
            <ul style="line-height: 1.8;">
                <li>Potholes</li>
                <li>Cracks</li>
                <li>Road Damage</li>
                <li>Safety Hazards</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with guide_col2:
        st.markdown("""
        <div class="card">
            <h4>Priority Levels:</h4>
            <ul style="line-height: 1.8;">
                <li><b>Low</b> - Minor damage</li>
                <li><b>Medium</b> - Noticeable damage</li>
                <li><b>High</b> - Safety concern</li>
                <li><b>Emergency</b> - Immediate danger</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)