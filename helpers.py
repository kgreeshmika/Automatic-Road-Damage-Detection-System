import os
from pathlib import Path
from PIL import Image
import uuid

# Create directories for storing images
UPLOAD_DIR = Path(__file__).parent / "uploads"
DETECTED_DIR = Path(__file__).parent / "detected"

UPLOAD_DIR.mkdir(exist_ok=True)
DETECTED_DIR.mkdir(exist_ok=True)

def save_image(image, directory, prefix="img"):
    """Save image to disk and return the file path"""
    filename = f"{prefix}_{uuid.uuid4().hex}.png"
    filepath = directory / filename

    if isinstance(image, Image.Image):
        image.save(filepath)
    else:
        Image.fromarray(image).save(filepath)

    return str(filepath)

def delete_image(filepath):
    """Delete image file from disk"""
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
            return True
    except Exception as e:
        print(f"Error deleting file {filepath}: {e}")
    return False

def format_timestamp(timestamp_str):
    """Format timestamp for display"""
    from datetime import datetime
    try:
        dt = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        return dt.strftime("%b %d, %Y %I:%M %p")
    except:
        return timestamp_str
