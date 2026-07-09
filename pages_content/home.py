"""
Home Page Content
"""

from networkx import center
import streamlit as st

def render():
    """Render home page"""
    st.markdown("""
    <div class="card hero" style="padding:50px;text-align:center;">
        <div style="font-size:70px;">🛰️</div>
        <h1 style="font-size:42px;margin-bottom:10px;color:white;font-weight:700;">
                Automated Road Damage Detection
        </h1>
        <h3 style="color:#a855f7;margin-bottom:25px;font-weight:500px;">
                Using UAV Images & Deep Learning Techniques
        </h3>
        <p style="font-size:18px;color:#cbd5e1;max-width:850px;margin:auto;line-height:1.8;">
              Detect potholes, longitudinal cracks, transverse cracks and alligator cracks
            using a YOLOv8 deep learning model on UAV imagery and road photographs.
            The system enables citizens and authorities to identify road damage,
            report issues and monitor repairs efficiently.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    #Hero Section
    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.markdown("""
            <div class="dashboard-card">
                <h3>96%</h3>
                <p>Detection Accuracy</p>
            </div>
        """,unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="dashboard-card">
                <h3>4</h3>
                <p>Damage Types</p>
            </div>
        """,unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="dashboard-card">
                <h3>YOLOv8</h3>
                <p>Deep Learning Model</p>
            </div>
        """,unsafe_allow_html=True)

    with col4:
        st.markdown("""
            <div class="dashboard-card">
                <h3>24/7</h3>
                <p>AI Monitoring</p>
            </div>
        """,unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Introduction
    st.markdown("""
    <div class="card hero">
        <h3>Project Overview</h3>
        <p style="font-size: 1.1rem; line-height: 1.8; color: #cbd5e1;">
            Our advanced AI-powered system uses YOLOv8 deep learning technology to detect and classify
            road damage including potholes, cracks, and other infrastructure issues. Help us make roads
            safer by reporting damage in your community.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Features

    st.markdown("""
<div style="text-align:center;margin:50px 0 30px 0;">

<h2 style="font-size:38px;">
Why Choose Our System?
</h2>

<p style="
color:#94a3b8;
font-size:18px;
max-width:700px;
margin:auto;">

AI-powered inspection built for fast, accurate and reliable
road damage detection using UAV imagery and deep learning.

</p>

</div>
""", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card feature-card" style="text-align: center;">
            <div style="font-size: 60px; margin-bottom: 18px;">🤖</div>
            <h3>AI Detection</h3>
            <p style="color: #cbd5e1;">Upload UAV or road images and receive instant AI-powered damage detection with bounding boxes and confidence scores.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card feature-card" style="text-align: center;">
            <div style="font-size: 60px; margin-bottom: 18px;">📍</div>
            <h3>Report Damage</h3>
            <p style="color: #cbd5e1;">Submit road damage reports and notify authorities for quicker maintenance and infrastructure management.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card feature-card" style="text-align: center;">
            <div style="font-size: 60px; margin-bottom: 18px;">📈</div>
            <h3>Track Status</h3>
            <p style="color: #cbd5e1;">Monitor submitted reports and track maintenance progress through the complete repair lifecycle.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Damage types
    st.markdown("""
<div style="text-align:center;margin:60px 0 30px;">

<h2>
Damage Categories Detected
</h2>

<p style="color:#94a3b8;">
The trained YOLOv8 model identifies four common road surface damages.

</p>

</div>
""", unsafe_allow_html=True)

    damage_col1, damage_col2, damage_col3, damage_col4 = st.columns(4)

    with damage_col1:
        st.markdown("""
        <div class="card hero" style="text-align: center;border-top:4px solid #3b82f6">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🔹</div>
            <h4>Longitudinal Cracks</h4>
            <p style="color: #cbd5e1;">Parallel to road direction</p>
        </div>
        """, unsafe_allow_html=True)

    with damage_col2:
        st.markdown("""
        <div class="card hero" style="text-align: center;border-top:4px solid #8b5cf6;">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">➖</div>
            <h4>Transverse Cracks</h4>
            <p style="color: #cbd5e1;">Perpendicular to road</p>
        </div>
        """, unsafe_allow_html=True)

    with damage_col3:
        st.markdown("""
        <div class="card hero" style="text-align: center;border-top:4px solid #f59e0b;">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🕸️</div>
            <h4>Alligator Cracks</h4>
            <p style="color: #cbd5e1;">Interconnected pattern</p>
        </div>
        """, unsafe_allow_html=True)

    with damage_col4:
        st.markdown("""
        <div class="card hero" style="text-align: center;border-top:4px solid #ef4444;">
            <div style="font-size: 2.5rem; margin-bottom: 0.5rem;">🕳️</div>
            <h4>Potholes</h4>
            <p style="color: #cbd5e1;">Holes and depressions</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # How it works
    st.markdown("""
    <div style="text-align:center;margin:60px 0 30px;">
        <h2>How Our AI Works</h2>
        <p style="color:#94a3b8;">
            From image upload to intelligent road damage analysis.
        </p>
    </div>
        <div style="display: flex; justify-content: space-around; align-items: center; flex-wrap: wrap; margin-top: 2rem;">
            <div style="text-align: center; padding: 1rem; flex: 1; min-width: 200px;">
                <div style="
                    width:70px;
                    height:70px;
                    margin:auto;
                    border-radius:50%;
                    background:linear-gradient(145deg,rgba(30,41,59,.95),rgba(15,23,42,.95));
                    border:2px solid rgba(168,85,247,.35);
                    display:flex;
                    justify-content:center;
                    align-items:center;
                    font-size:28px;
                    font-weight:bold;
                    color:white;">
                            1
                </div>
                <h4>Upload Image</h4>
                <p style="color: #cbd5e1;">Take or upload a photo of road damage</p>
            </div>
            <div style="font-size: 2rem; color: #ccc;">→</div>
            <div style="text-align: center; padding: 1rem; flex: 1; min-width: 200px;">
                <div style="
                    width:70px;
                    height:70px;
                    margin:auto;
                    border-radius:50%;
                    background:linear-gradient(145deg,rgba(30,41,59,.95),rgba(15,23,42,.95));
                    border:2px solid rgba(168,85,247,.35);
                    display:flex;
                    justify-content:center;
                    align-items:center;
                    font-size:28px;
                    font-weight:bold;
                    color:white;">
                            2
                </div>
                <h4>AI Analysis</h4>
                <p style="color: #cbd5e1;">Our AI detects and classifies damage</p>
            </div>
            <div style="font-size: 2rem; color: #ccc;">→</div>
            <div style="text-align: center; padding: 1rem; flex: 1; min-width: 200px;">
                <div style="
                    width:70px;
                    height:70px;
                    margin:auto;
                    border-radius:50%;
                    background:linear-gradient(145deg,rgba(30,41,59,.95),rgba(15,23,42,.95));
                    border:2px solid rgba(168,85,247,.35);
                    display:flex;
                    justify-content:center;
                    align-items:center;
                    font-size:28px;
                    font-weight:bold;
                    color:white;">
                            3
                </div>
                <h4>Get Results</h4>
                <p style="color: #cbd5e1;">View severity and detailed analysis</p>
            </div>
            <div style="font-size: 2rem; color: #ccc;">→</div>
            <div style="text-align: center; padding: 1rem; flex: 1; min-width: 200px;">
                <div style="
                    width:70px;
                    height:70px;
                    margin:auto;
                    border-radius:50%;
                    background:linear-gradient(145deg,rgba(30,41,59,.95),rgba(15,23,42,.95));
                    border:2px solid rgba(168,85,247,.35);
                    display:flex;
                    justify-content:center;
                    align-items:center;
                    font-size:28px;
                    font-weight:bold;
                    color:white;">
                            4
                </div>
                <h4>Track Status</h4>
                <p style="color: #cbd5e1;">Monitor repair progress</p>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Call to action
    st.markdown("""
        <div class="cta-card">
            <h2>🚀 Ready to Detect Damage?</h2>
            <p>
                Experience AI-powered road inspection using UAV imagery and
                YOLOv8 technology. Upload an image and receive instant
                damage detection results with high accuracy.
            </p>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    left, center, right = st.columns([3, 2, 3])
   
    with center:
        if st.button("Start Detection →", use_container_width=True):
            st.query_params.page = "image_detection"
            st.rerun()

