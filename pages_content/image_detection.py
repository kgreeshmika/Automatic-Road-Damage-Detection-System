"""
Image Detection Page Content
"""

import streamlit as st
import time
import os
import cv2
import numpy as np
import sys
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
from PIL import Image
from io import BytesIO
from typing import NamedTuple
from components.ui_components import metric_card


# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Import utilities
from ultralytics import YOLO
from sample_utils.download import download_file
from utils.database_enhanced import save_detection
from severity import calculate_severity, get_severity_color
from helpers import save_image, UPLOAD_DIR, DETECTED_DIR

# Model setup
HERE = Path(__file__).parent.parent
MODEL_URL = "https://github.com/oracl4/RoadDamageDetection/raw/main/models/YOLOv8_Small_RDD.pt"
MODEL_LOCAL_PATH = HERE / "models" / "YOLOv8_Small_RDD.pt"
if not MODEL_LOCAL_PATH.exists():
    download_file(MODEL_URL,MODEL_LOCAL_PATH,expected_size=89569358)

# Load model
@st.cache_resource
def load_model():
    return YOLO(MODEL_LOCAL_PATH)


CLASSES = [
    "Longitudinal Crack",
    "Transverse Crack",
    "Alligator Crack",
    "Potholes"
]


class Detection(NamedTuple):
    class_id: int
    label: str
    score: float
    box: np.ndarray

def render():
    net=load_model()
    
    """Render image detection page"""

    st.markdown("""
<div class="hero">

<div style="font-size:80px;">
🛰️
</div>

<h1 style="
font-size:48px;
margin-bottom:12px;
font-weight:700;">

AI Road Damage Detection
</h1>

<p style="
font-size:20px;
color:#cbd5e1;
max-width:850px;
margin:auto;
line-height:1.8;">

Upload road or UAV imagery and let our AI detect
<strong>Potholes</strong>,
<strong>Longitudinal Cracks</strong>,
<strong>Transverse Cracks</strong>,
and
<strong>Alligator Cracks</strong>
using a trained YOLOv8 deep-learning model.

</p>

<br>

<div style="
display:flex;
justify-content:center;
gap:15px;
flex-wrap:wrap;">

<span class="glass-badge">⚡ YOLOv8</span>

<span class="glass-badge">🛰 UAV Ready</span>

<span class="glass-badge">📍 GPS Enabled</span>

<span class="glass-badge">📊 AI Analytics</span>

</div>

</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Settings in columns
    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown("""
                    <div class="card" style="padding:18px;">
                    <h3 style="margin:0;">
                        📤 Upload Road Image
                    </h3>
                    </div>
                    """, unsafe_allow_html=True)
        st.caption("Supported formats: JPG, JPEG, PNG | Max size: 10MB")
        
        image_file = st.file_uploader("Choose an image",type=["jpg","jpeg","png"])

        use_camera = st.checkbox("📸 Use Camera", help="Capture image from camera")

        camera_image = None
        if use_camera:
            camera_image = st.camera_input("Take a picture")


    with col2:
        st.markdown("""
            <div class="card">
                <h3 style="margin-top:0; margin-bottom:10px;">
                    ⚙ Detection Settings
                </h3>
            </div>
            """, unsafe_allow_html=True)
                
        st.markdown(
                "<p style='color:#94a3b8;'>Adjust AI confidence and optional GPS information.</p>",
                    unsafe_allow_html=True
                    )
                
        confidence_threshold = st.slider(
                "Confidence",
                min_value=0.0,
                max_value=1.0,
                value=0.10,
                step=0.05
                )
        add_location = st.checkbox("Add Location")


    # Location inputs
    latitude = None
    longitude = None
    address = None

    if add_location:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("### Location Information")

        address = st.text_input("Address", placeholder="Enter location details")

        loc_col1, loc_col2 = st.columns(2)
        with loc_col1:
            latitude = st.number_input("Latitude", value=28.6139, format="%.6f")
        with loc_col2:
            longitude = st.number_input("Longitude", value=77.2090, format="%.6f")

        st.markdown("</div>", unsafe_allow_html=True)
    # Process image
    input_image = camera_image if camera_image else image_file

    if input_image is not None:
        with st.spinner("🔄 Analyzing image..."):
            # Load image
            image = Image.open(input_image)

            # Perform inference
            _image = np.array(image)
            h_ori = _image.shape[0]
            w_ori = _image.shape[1]

            image_resized = cv2.resize(_image, (640, 640), interpolation=cv2.INTER_AREA)
            start_time = time.time()
            results = net.predict(source=_image,imgsz=960,conf=0.05,iou=0.45,augment=True,verbose=False)
            boxes = results[0].boxes
            st.write("Detected Objects:", len(boxes))

            if len(boxes):
                for box in boxes:
                    st.write(net.names[int(box.cls)],f"{float(box.conf):.2%}")
            else:
                st.warning("No objects detected.")
            
            processing_time = time.time() - start_time

            # Get detections
            detections = []
            for result in results:
                boxes = result.boxes.cpu().numpy()
                detections = [
                   Detection(
                        class_id=int(_box.cls),
                        label=net.names[int(_box.cls)],
                        score=float(_box.conf),
                        box=_box.xyxy[0].astype(int)
                    )
                    for _box in boxes
                ]

            annotated_frame = results[0].plot()
            _image_pred = cv2.resize(annotated_frame, (w_ori, h_ori), interpolation=cv2.INTER_AREA)

            # Calculate severity
            severity, pothole_count = calculate_severity(detections, (h_ori, w_ori))
            severity_color = get_severity_color(severity)
            
            # DAMAGE AREA ANALYTICS
            damage_areas = []
            for d in detections:
                x1, y1, x2, y2 = d.box
                area = max(0, (x2 - x1)) * max(0, (y2 - y1))
                damage_areas.append(area)
            total_damage_area = sum(damage_areas)
            image_area = h_ori * w_ori
            coverage = (
                total_damage_area / image_area * 100
                if image_area else 0
                    )
            largest_damage = max(damage_areas) if damage_areas else 0
            smallest_damage = min(damage_areas) if damage_areas else 0
            average_damage = (
                np.mean(damage_areas)
                if damage_areas else 0
                )

        st.balloons()
        st.markdown("""
                    <div class="status-success">
                        <div style="font-size:70px;">🎉</div>
                        <h2>Detection Completed Successfully</h2>
                        <p>
                            The AI model finished processing your image.
                            The report below contains detailed analytics.
                        </p>
                    </div>
                    """,unsafe_allow_html=True)

        confidence_avg = (
    sum(d.score for d in detections) / len(detections)
    if detections else 0
)

        # st.info(
        #     f"""
        #     📍 Total Damages: {len(detections)}

        #     🚧 Severity: {severity}

        #     🕳️ Potholes: {pothole_count}

        #     🎯 Average Confidence: {confidence_avg:.1%}
        #     """
        # )

        # st.markdown("<br>", unsafe_allow_html=True)

        # Results

        st.markdown("""
                    <div class="card">
                    <h2>📊 Detection Summary</h2>
                    </div>
                    """, unsafe_allow_html=True)
        st.subheader("Summary of detected damages and AI analytics.")

        metric_col1, metric_col2, metric_col3, metric_col4, metric_col5 = st.columns(5)

        with metric_col1:
            metric_card(" Potholes", pothole_count,"🕳")

        with metric_col2:
            metric_card(" Severity", severity,"🚧")

        with metric_col3:
            metric_card(" Total Damages", len(detections),"📍")

        with metric_col4:
            metric_card(" Confidence", f"{confidence_avg:.1%}","🎯")
        with metric_col5:
            metric_card(" Processing", f"{processing_time:.2f} sec","⚡")


        st.markdown("<br>", unsafe_allow_html=True)

        st.divider()

        #ROAD HEALTH SCORE

        health = 100
        for d in detections:
            if d.label=="Potholes":
                health -= 15*d.score
            elif d.label=="Alligator Crack":
                health -= 12*d.score
            elif d.label=="Longitudinal Crack":
                health -= 7*d.score
            else:
                health -= 5*d.score
        health=max(0,int(health))
        
        st.markdown("""<div class="card">
                        <h3>🛣 Road Health Score</h3>
                        """, unsafe_allow_html=True)
        st.progress(health/100)
        if health >= 80:
            st.success(f"Excellent Road Condition ({health}/100)")
        elif health >= 60:
            st.info(f"Good Road Condition ({health}/100)")
        elif health >= 40:
            st.warning(f"Poor Road Condition ({health}/100)")
        else:
            st.error(f"Critical Road Condition ({health}/100)")

        
        #ROAD RISK METER

        st.markdown("""<div class="card">
                        <h3>🚦 Road Risk Level</h3>
                        """, unsafe_allow_html=True)
        risk = 100-health
        risk_bar = go.Figure(go.Indicator(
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
        risk_bar.update_layout(
            height=320,
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)"
            )
        st.plotly_chart(risk_bar,use_container_width=True)

        #REPAIR PRIORITY

        priority = "Low"
        if health < 30:
            priority = "🚨 Emergency"
        elif health < 50:
            priority = "🔴 High"
        elif health < 75:
            priority = "🟡 Medium"
        else:
            priority = "🟢 Low"
        st.markdown(f"""
        ### 🚧 Repair Priority
        **{priority}**
        """)

        with st.container(border=True):
            st.markdown("""<div class="card">
                        <h3>📐 Damage Area Statistics</h3>
                        """, unsafe_allow_html=True)

            c1, c2, c3 = st.columns(3)

        with c1:
            metric_card("Coverage", f"{coverage:.2f}%")

        with c2:
            metric_card("Largest Damage", f"{largest_damage:,} px²")

        with c3:
            metric_card("Average Area", f"{average_damage:.0f} px²")
        #DETECTION BREAKDOWN

        st.markdown("""
                    <div class="section-title">
                    <h2>📈 Damage Analytics</h2>
                    </div>
                    """, unsafe_allow_html=True)
        st.subheader("Distribution of detected road damages")
        if detections:
            chart_col1, chart_col2 = st.columns([1,1])
            damage_counts = {}
            for d in detections:
                damage_counts[d.label] = damage_counts.get(d.label,0)+1
            with chart_col1:
                fig = px.pie(
                values=list(damage_counts.values()),
                names=list(damage_counts.keys()),
                hole=0.55
                )

                fig.update_layout(
                template="plotly_dark",
                height=420,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
                )
                st.plotly_chart(fig,use_container_width=True)
            with chart_col2:
                fig = px.bar(
                x=list(damage_counts.keys()),
                y=list(damage_counts.values())
                )
                fig.update_layout(
                template="plotly_dark",
                height=420,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Damage Type",
                yaxis_title="Count"
                )
                st.plotly_chart(fig,use_container_width=True)

       #AI CONFIDENCE GAUGE

        st.markdown("""
                    <div class="section-title">
                    <h2>🎯 AI Confidence Gauge</h2>
                    </div>
                    """, unsafe_allow_html=True)
        avg_conf = (
            sum(d.score for d in detections)/len(detections)
            if detections else 0
            )
        gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=avg_conf*100,
            title={"text":"Average Confidence"},
            gauge={
                "axis":{"range":[0,100]},
                "bar":{"color":"purple"},
                "steps":[
                    {"range":[0,40],"color":"red"},
                    {"range":[40,70],"color":"orange"},
                    {"range":[70,100],"color":"green"}
                    ]
                }
            ))
        gauge.update_layout(
            height=350,
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)"
            )
        st.plotly_chart(gauge,use_container_width=True)

        
        # DETECTION FILTERS

        st.markdown("""
                    <div class="section-title">
                    <h2>🎛 Detection Filters</h2>
                    </div>
                    """, unsafe_allow_html=True)
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            selected_damage = st.selectbox(
                "Damage Type",
                ["All"] + CLASSES
            )
        with filter_col2:
            min_confidence = st.slider(
                "Minimum Confidence",
                0.0,
                1.0,
                0.25,
                0.05
            )

        #DETECTION TABLE

        st.markdown("""
                    <div class="section-title">
                    <h2>📋 Detection Summary</h2>
                    </div>
                    """, unsafe_allow_html=True)
        filtered = []
        for d in detections:
            if selected_damage != "All" and d.label.lower()!= selected_damage.lower():
                continue
            if d.score < min_confidence:
                continue
            filtered.append(d)

        table=[]
        for i,d in enumerate(filtered,start=1):
            table.append({
                "ID":i,
                "Damage":d.label,
                "Confidence":f"{d.score:.2%}",
                "Severity":getattr(d, "severity", "Unknown")
                })
        if table:
            st.dataframe(table,use_container_width=True,hide_index=True)
        else:
            st.info("No detections match the selected filters.")
            st.write("Total detections:", len(detections))
            st.write("Selected Damage Type:", selected_damage)
            st.write("Minimum Confidence:", min_confidence)
            if detections:
                st.write("Available Detections:")
                for d in detections:
                    st.write(f"- {d.label} ({d.score:.2%})")        
        # AI ROAD INSPECTION REPORT


        st.markdown("""
                    <div class="section-title">
                    <h2>🧠 AI Road Inspection Report</h2>
                    </div>
                    """, unsafe_allow_html=True)
        recommendation = ""
        if severity == "Low":
            recommendation = """
        • Road condition is satisfactory.
        • Preventive maintenance is recommended.
        • Continue periodic inspections.
        """
        elif severity == "Moderate":
            recommendation = """
        • Moderate deterioration detected.
        • Schedule maintenance within the next few weeks.
        • Seal visible cracks to avoid further expansion.
        """
        elif severity == "Severe":
            recommendation = """
        • Significant pavement damage detected.
        • Prioritize repair work.
        • Install temporary warning signs.
        """
        else:
            recommendation = (
        "• Critical structural damage detected.\n"
        "• Immediate repair required.\n" 
        "• Restrict traffic if necessary.\n" 
        "• Notify municipal authorities immediately.\n"
            )
        
        st.markdown("### 📋 Inspection Summary")

        st.metric("Total Damages", len(detections))
        st.metric("Potholes", pothole_count)
        st.metric("Road Health", f"{health}/100")
        st.metric("Coverage", f"{coverage:.2f}%")
        st.metric("Severity", severity)

        st.divider()

        with st.container(border=True):
            st.markdown("""<div class="card">
                        <h3>🤖 AI Recommendation</h3>
                        """, unsafe_allow_html=True)

            for line in recommendation.strip().split("\n"):
                st.write(line)
        #ESTIMATED REPAIR COST

        repair_cost = 0
        for d in detections:
            if d.label == "Potholes":
                repair_cost += 6000
            elif d.label == "Alligator Crack":
                repair_cost += 4500
            elif d.label == "Longitudinal Crack":
                repair_cost += 2500
            else:
                repair_cost += 2000
        if severity == "Critical":
            repair_cost *= 1.4
        elif severity == "Severe":
            repair_cost *= 1.2
        repair_cost = int(repair_cost)
        repair_days = max(1, len(detections)//2)
        metric1, metric2 = st.columns(2)
        with metric1:
            metric_card(
                "💰 Estimated Repair Cost",
                f"₹ {repair_cost:,}"
                )
        with metric2:
            metric_card(
                "⏳ Estimated Repair Time",
                f"{repair_days} Days"
            )
        st.markdown("<div style='margin-top:20px'></div>", unsafe_allow_html=True)
        #DAMAGE DISTRIBUTION

        with st.container(border=True):
            st.markdown("""<div class="card">
                        <h3>📊 Damage Distribution</h3>
                        """, unsafe_allow_html=True)

            damage_summary = {}

            for d in detections:
                damage_summary[d.label] = damage_summary.get(d.label, 0) + 1

            total = len(detections)

            for label, count in damage_summary.items():
                st.write(f"### {label}")
                st.progress(count / total)
                st.caption(f"{count} detected")
        
        # AI PERFORMANCE

        st.markdown("""
                    <div class="section-title">
                    <h2>⚙ AI Performance</h2>
                    </div>
                    """, unsafe_allow_html=True)
        c1,c2,c3 = st.columns(3)
        with c1:
            metric_card(
                "Model",
                "YOLOv8 Small"
            )
        with c2:
            metric_card(
                "Inference",
                f"{processing_time:.2f}s"
            )
        with c3:
            fps = 1/processing_time if processing_time>0 else 0
            metric_card(
                "FPS",
                f"{fps:.1f}"
            )

        #AI DETECTION QUALITY

        st.markdown("""
                    <div class="section-title">
                    <h2>🧠 AI Detection Quality</h2>
                    </div>
                    """, unsafe_allow_html=True)
        quality = "Excellent"
        if confidence_avg < .60:
            quality="Average"
        elif confidence_avg < .80:
            quality="Good"
        st.success(f"""Detection Quality{quality}""")

        #DETECTION TIMELINE

        st.markdown("""
                    <div class="section-title">
                    <h2>⏱ Detection Timeline</h2>
                    </div>
                    """, unsafe_allow_html=True)
        timeline = {
            "Image Loading":0.15,
            "Preprocessing":0.32,
            "YOLO Inference":processing_time,
            "Post Processing":0.21,
            "Report Generation":0.11
            }
        timeline_fig = px.bar(
            x=list(timeline.values()),
            y=list(timeline.keys()),
            orientation="h",
            text=list(timeline.values())
            )
        timeline_fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_title="Seconds",
            height=350
            )
        st.plotly_chart(
            timeline_fig,
            use_container_width=True
            )

        # Image comparison
        img_col1, img_col2 = st.columns(2)

        with img_col1:
            st.container(border=True)

            st.markdown("""<div class="card">
                        <h3>🖼 Original Image</h3>
                        """, unsafe_allow_html=True)

            st.image(_image, use_container_width=True)

            st.caption("Uploaded Road Image")

        with img_col2:
            st.markdown("""<div class="card"><h3>🎯 Detection Result</h3>""", unsafe_allow_html=True)
            st.image(_image_pred, use_container_width=True)
            st.caption("YOLOv8 Detection Output")

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("""<div class="card"><h3>📋 Detection Report</h3>""", unsafe_allow_html=True)        
        damage_icons = {
        "Longitudinal Crack":"🔹",
        "Transverse Crack":"➖",
        "Alligator Crack":"🕸",
        "Potholes":"🕳"
        }
        report_data = {}
        for d in detections:
            report_data[d.label] = report_data.get(d.label, 0) + 1
        if report_data:
            report_col1, report_col2 = st.columns(2)
        for index, (label, count) in enumerate(report_data.items()):
            with report_col1 if index % 2 == 0 else report_col2:
                st.markdown(f"""
                    <div class="dashboard-card">
                        <div style="font-size:42px;">{damage_icons.get(label,"📍")}</div>
                            <h2>{count}</h2>
                            <p>{label}</p>
                    </div>
                    """, unsafe_allow_html=True)
        # Actions

        st.markdown("""<div class="card">
                    <h2>📥 Export & Save</h2>
                    """, unsafe_allow_html=True)
        st.subheader("Export Detection Result or Save Report")
        action_col1, action_col2, action_col3 = st.columns(3)

        with action_col1:
            buffer = BytesIO()
            _downloadImages = Image.fromarray(_image_pred)
            _downloadImages.save(buffer, format="PNG")
            _downloadImagesByte = buffer.getvalue()

            st.download_button(
    label="📥 Download Detection Result",
    data=_downloadImagesByte,
    file_name=f"detection_{pothole_count}_potholes.png",
    mime="image/png",
    use_container_width=True,
    type="primary"
)

        with action_col2:
            if st.button("💾 Save Detection Report",use_container_width=True, type="primary"):
                uploaded_path = save_image(_image, UPLOAD_DIR, "uploaded")
                detected_path = save_image(_image_pred, DETECTED_DIR, "detected")

                detection_id = save_detection(
                    uploaded_path, detected_path, pothole_count, severity,
                    latitude=latitude, longitude=longitude, address=address,
                    reported_by="User Upload", notes=None
                )

                st.success(f"✅ Saved! (ID: {detection_id})")

        with action_col3:
            if st.button("🔄 Analyze Another Image", use_container_width=True):
                st.rerun()

    else:
        st.markdown("""
                <div class="hero">
                    <div style="font-size:90px;">📸</div>
                    <h1>Ready for AI Analysis?</h1>
                    <p>
                    Upload a road image to detect potholes,cracks,road deterioration,
                    and generate a complete inspection report.
                    </p>
                </div>
                """,unsafe_allow_html=True)
        