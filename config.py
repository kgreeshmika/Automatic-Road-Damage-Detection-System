"""
Configuration file for Road Damage Detection System
"""
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
DETECTED_DIR = BASE_DIR / "detected"
MODELS_DIR = BASE_DIR / "models"
STYLES_DIR = BASE_DIR / "styles"

# Database
DATABASE_PATH = BASE_DIR / "pothole_detection.db"

# Model configuration
MODEL_URL = "https://github.com/oracl4/RoadDamageDetection/raw/main/models/YOLOv8_Small_RDD.pt"
MODEL_LOCAL_PATH = MODELS_DIR / "YOLOv8_Small_RDD.pt"
MODEL_EXPECTED_SIZE = 89569358

# Detection classes
CLASSES = [
    "Longitudinal Crack",
    "Transverse Crack",
    "Alligator Crack",
    "Potholes"
]

# Severity configuration
SEVERITY_LEVELS = {
    "None": {"color": "#28a745", "priority": 0},
    "Minor": {"color": "#ffc107", "priority": 1},
    "Moderate": {"color": "#fd7e14", "priority": 2},
    "Severe": {"color": "#dc3545", "priority": 3},
    "Critical": {"color": "#6f42c1", "priority": 4}
}

# Status options
STATUS_OPTIONS = ["Pending", "Under Inspection", "Repair in Progress", "Resolved"]

# App configuration
APP_TITLE = "AI-Powered Road Damage Detection System"
APP_ICON = "🛣️"
PAGE_LAYOUT = "wide"

# Email configuration (for notifications)
ENABLE_EMAIL_NOTIFICATIONS = False
ADMIN_EMAIL = "admin@roaddamage.com"

# Map configuration
DEFAULT_MAP_LOCATION = [28.6139, 77.2090]  # Delhi, India - Change to your location
DEFAULT_MAP_ZOOM = 12
