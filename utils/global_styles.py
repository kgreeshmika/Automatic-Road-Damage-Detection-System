"""
Global CSS styles for the Road Damage Detection System
"""

def get_global_css():
    return """
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ===========================
   Animations
=========================== */

@keyframes fadeUp{
    from{
        opacity:0;
        transform:translateY(25px);
    }
    to{
        opacity:1;
        transform:translateY(0);
    }
}

@keyframes glow{
    0%{
        box-shadow:0 0 0 rgba(139,92,246,.2);
    }
    50%{
        box-shadow:0 0 25px rgba(139,92,246,.45);
    }
    100%{
        box-shadow:0 0 0 rgba(139,92,246,.2);
    }
}

/* ===========================
   Hide Streamlit UI
=========================== */

#MainMenu{
    visibility:hidden;
}

header{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

[data-testid="stSidebar"]{
    display:none;
}

/* ===========================
   Main App
=========================== */

html,
body,
.stApp{
    font-family:'Inter',sans-serif;
    color:white;
}

.stApp{
    background:
    radial-gradient(circle at 15% 20%,rgba(139,92,246,.25),transparent 28%),
    radial-gradient(circle at 85% 75%,rgba(6,182,212,.18),transparent 24%),
    linear-gradient(135deg,#020617,#0f172a,#111827);
}

/* ===========================
   Block Container
=========================== */

.main .block-container{

    max-width:1350px;

    margin:auto;

    padding-top:20px;

    padding-left:28px;

    padding-right:28px;

    padding-bottom:40px;

}

/* ===========================
   Navbar
=========================== */

.top-navbar{

    display:flex;

    justify-content:space-between;

    align-items:center;

    padding:18px 30px;

    margin-bottom:35px;

    position:sticky;

    top:12px;

    z-index:999;

    border-radius:22px;

    background:rgba(15,23,42,.82);

    backdrop-filter:blur(22px);

    border:1px solid rgba(139,92,246,.20);

    box-shadow:

    0 15px 35px rgba(0,0,0,.35),

    0 0 35px rgba(139,92,246,.08);

}

.navbar-brand{

    font-size:30px;

    font-weight:800;

    background:linear-gradient(90deg,#8B5CF6,#06B6D4);

    -webkit-background-clip:text;

    -webkit-text-fill-color:transparent;

}

.navbar-menu{

    display:flex;

    align-items:center;

    gap:12px;

}

.nav-link{

    text-decoration:none;

    color:#e2e8f0;

    padding:12px 18px;

    border-radius:14px;

    font-weight:600;

    transition:.30s;

}

.nav-link:hover{

    background:rgba(139,92,246,.18);

    color:white;

    transform:translateY(-2px);

}

.nav-link.active{

    background:linear-gradient(
        135deg,
        rgba(139,92,246,.25),
        rgba(6,182,212,.12)
    );

    border:1px solid rgba(139,92,246,.30);

    color:white;

}

/* ===========================
   Hero
=========================== */

.hero{

    animation:fadeUp .7s ease;

    padding:60px;

    text-align:center;

    border-radius:28px;

    margin-bottom:35px;

    background:
    linear-gradient(
        135deg,
        rgba(139,92,246,.15),
        rgba(30,41,59,.90)
    );

    border:1px solid rgba(168,85,247,.22);

    backdrop-filter:blur(20px);

}

.hero h1{

    font-size:50px;

    font-weight:800;

    color:white;

    margin-bottom:15px;

}

.hero p{

    color:#cbd5e1;

    font-size:18px;

    max-width:760px;

    margin:auto;

}

/* ===========================
   Content
=========================== */

.content-container{

    animation:fadeUp .7s ease;

}
/* ===========================
   Dashboard Cards
=========================== */

.dashboard-card{

    animation:fadeUp .7s ease;

    background:
    linear-gradient(
        160deg,
        rgba(30,41,59,.95),
        rgba(15,23,42,.95)
    );

    border:1px solid rgba(168,85,247,.18);

    border-radius:24px;

    padding:28px;

    min-height:180px;

    color:white;

    transition:.30s;

    box-shadow:
    0 15px 35px rgba(0,0,0,.35);

}

.dashboard-card:hover{

    transform:translateY(-8px);

    border-color:#a855f7;

    box-shadow:

    0 20px 45px rgba(168,85,247,.20);

}

.metric-card{

    background:rgba(255,255,255,.04);

    border-radius:20px;

    padding:22px;

}

/* ===========================
   Generic Cards
=========================== */

.card{

    animation:fadeUp .7s ease;

    background:rgba(15,23,42,.78);

    border:1px solid rgba(168,85,247,.15);

    border-radius:24px;

    padding:24px;

    backdrop-filter:blur(18px);

    box-shadow:

    0 12px 30px rgba(0,0,0,.30);

    color:white;

    transition:.30s;

}

.card:hover{

    transform:translateY(-6px);

    border-color:#a855f7;

}

.glass-card{

    background:rgba(255,255,255,.05);

    border:1px solid rgba(255,255,255,.10);

    backdrop-filter:blur(15px);

    border-radius:18px;

    padding:18px;

}

/* ===========================
   Section Titles
=========================== */

.section-title{

    margin-top:25px;

    margin-bottom:22px;

    padding:20px;

    border-radius:20px;

    background:

    linear-gradient(
        135deg,
        rgba(124,58,237,.18),
        rgba(30,41,59,.35)
    );

    border:1px solid rgba(168,85,247,.18);

}

.section-title h2{

    margin:0;

    font-size:30px;

    color:white;

}

.section-title p{

    margin-top:8px;

    color:#cbd5e1;

}

/* ===========================
   Premium Purple Buttons
=========================== */

.stButton > button,
.stFormSubmitButton > button {

    width:100%;

    height:54px;

    border-radius:18px;

    border:1px solid rgba(168,85,247,.30);

    background:
    linear-gradient(
        135deg,
        rgba(30,41,59,.95),
        rgba(15,23,42,.95)
    );

    color:white;

    font-weight:700;

    font-size:17px;

    transition:.35s;

    box-shadow:
    0 8px 22px rgba(139,92,246,.20);

}

.stButton > button:hover,
.stFormSubmitButton > button:hover{

    transform:translateY(-4px);

    border-color:#A855F7;

    background:
    linear-gradient(
        135deg,
        rgba(45,55,72,.98),
        rgba(17,24,39,.98)
    );

    box-shadow:
    0 14px 35px rgba(139,92,246,.35);

}

.stButton > button:active,
.stFormSubmitButton > button:active{

    transform:scale(.98);

}
/* ===========================
   Text Inputs
=========================== */

.stTextInput input,
.stTextArea textarea,
.stSelectbox select{

    background:#1E293B !important;

    color:white !important;

    border-radius:14px !important;

    border:1px solid rgba(255,255,255,.08) !important;

}

.stTextInput input:focus,
.stTextArea textarea:focus{

    border-color:#8B5CF6 !important;

}

/* ===========================
   File Uploader
=========================== */

[data-testid="stFileUploader"]{

    background:rgba(255,255,255,.04);

    border:2px dashed #8B5CF6;

    border-radius:20px;

    padding:22px;

}

/* ===========================
   Progress
=========================== */

.stProgress{

    margin-top:10px;

    margin-bottom:10px;

}

/* ===========================
   Metrics
=========================== */

[data-testid="stMetric"]{

    background:rgba(255,255,255,.04);

    border-radius:18px;

    padding:18px;

}

[data-testid="stMetricValue"]{

    color:white;

    font-size:34px;

    font-weight:800;

}
/* ===========================
   Tables
=========================== */

table{

    width:100%;

    border-collapse:collapse;

}

thead tr{

    background:rgba(139,92,246,.18);

}

th{

    color:white;

    font-weight:700;

    padding:14px;

    text-align:left;

}

td{

    padding:14px;

    color:#e2e8f0;

    border-top:1px solid rgba(255,255,255,.08);

}

[data-testid="stDataFrame"]{

    border-radius:18px;

    overflow:hidden;

}

/* ===========================
   Expanders
=========================== */

details{

    background:rgba(255,255,255,.04);

    border-radius:18px;

    border:1px solid rgba(255,255,255,.08);

}

.streamlit-expanderHeader{

    color:white;

    font-weight:600;

}

/* ===========================
   Alerts
=========================== */

.stSuccess,
.stWarning,
.stInfo,
.stError{

    border-radius:18px;

}

/* ===========================
   Markdown
=========================== */

h1,h2,h3,h4,h5{

    color:white !important;

}

p,
span,
label,
li{

    color:#cbd5e1;

}

hr{

    border:none;

    height:1px;

    background:rgba(255,255,255,.08);

}

/* ===========================
   Plotly
=========================== */

.js-plotly-plot{

    border-radius:18px;

    overflow:hidden;

}

/* ===========================
   Images
=========================== */

img{

    border-radius:18px;

}

/* ===========================
   Utility Classes
=========================== */

.text-center{

    text-align:center;

}

.mt-1{

    margin-top:10px;

}

.mt-2{

    margin-top:20px;

}

.mt-3{

    margin-top:30px;

}

.mb-1{

    margin-bottom:10px;

}

.mb-2{

    margin-bottom:20px;

}

.mb-3{

    margin-bottom:30px;

}

.live-glow{

    animation:glow 2s infinite;

}

/* ===========================
   Status Badges
=========================== */

.status-success{

    color:#22c55e;

}

.status-warning{

    color:#facc15;

}

.status-danger{

    color:#ef4444;

}

.status-info{

    color:#38bdf8;

}

/* ===========================
   Responsive
=========================== */

@media (max-width:992px){

.top-navbar{

    flex-direction:column;

    gap:20px;

}

.navbar-menu{

    flex-wrap:wrap;

    justify-content:center;

}

.hero{

    padding:40px;

}

.hero h1{

    font-size:36px;

}

.dashboard-card{

    min-height:auto;

}

}

@media (max-width:768px){

.main .block-container{

    padding-left:14px;

    padding-right:14px;

}

.nav-link{

    width:100%;

    text-align:center;

}

.hero{

    padding:30px;

}

.hero h1{

    font-size:30px;

}

.hero p{

    font-size:15px;

}

}
/* ===========================
   Streamlit Containers
=========================== */

[data-testid="stVerticalBlockBorderWrapper"]{

    background:transparent;

    border:none;

    box-shadow:none;

    padding:0;

}

/* Remove unnecessary borders */

[data-testid="stForm"]{

    border:none !important;

    background:transparent !important;

    padding:0 !important;

}

[data-testid="stHorizontalBlock"]{

    gap:1rem;

}

/* Plotly modebar */

.modebar{

    background:transparent !important;

}

/* Scrollbar */

::-webkit-scrollbar{

    width:10px;

}

::-webkit-scrollbar-track{

    background:#111827;

}

::-webkit-scrollbar-thumb{

    background:#8B5CF6;

    border-radius:20px;

}

::-webkit-scrollbar-thumb:hover{

    background:#A855F7;

}

/* Links */

a{

    color:#8B5CF6;

}

a:hover{

    color:#C084FC;

}

/* Selection */

::selection{

    background:#8B5CF6;

    color:white;

}
/* ===========================
   Streamlit Metric Cards
=========================== */

[data-testid="stMetric"]{

    background:
    linear-gradient(
        160deg,
        rgba(30,41,59,.95),
        rgba(15,23,42,.95)
    );

    border:1px solid rgba(168,85,247,.18);

    border-radius:22px;

    padding:22px;

    transition:.3s;

    box-shadow:
    0 15px 35px rgba(0,0,0,.35);

}

[data-testid="stMetric"]:hover{

    transform:translateY(-6px);

    border-color:#A855F7;

    box-shadow:
    0 20px 40px rgba(168,85,247,.25);

}

[data-testid="stMetricLabel"]{

    color:#CBD5E1 !important;

}

[data-testid="stMetricValue"]{

    color:white !important;

    font-size:34px;

    font-weight:800;

}
</style>
"""