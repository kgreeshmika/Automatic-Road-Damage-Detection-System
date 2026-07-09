import numpy as np

def calculate_box_area(box):
    """Calculate the area of a bounding box"""
    x1, y1, x2, y2 = box
    width = x2 - x1
    height = y2 - y1
    return width * height

def calculate_severity(detections, image_shape):
    """
    Calculate severity based on pothole count and sizes

    Args:
        detections: List of Detection objects with bounding boxes
        image_shape: Tuple of (height, width) of the original image

    Returns:
        severity: String indicating severity level
        pothole_count: Number of potholes detected
    """
    if not detections:
        return "None", 0

    # Filter only potholes (class_id = 3)
    potholes = [d for d in detections if d.class_id == 3]
    pothole_count = len(potholes)

    if pothole_count == 0:
        return "None", 0

    # Calculate image area
    image_area = image_shape[0] * image_shape[1]

    # Calculate average pothole size relative to image
    total_area = 0
    for pothole in potholes:
        box_area = calculate_box_area(pothole.box)
        total_area += box_area

    avg_area = total_area / pothole_count
    area_ratio = avg_area / image_area

    # Determine severity based on count and size
    if pothole_count == 1:
        if area_ratio < 0.01:
            return "Minor", pothole_count
        elif area_ratio < 0.05:
            return "Moderate", pothole_count
        else:
            return "Severe", pothole_count
    elif pothole_count <= 3:
        if area_ratio < 0.02:
            return "Moderate", pothole_count
        else:
            return "Severe", pothole_count
    elif pothole_count <= 5:
        return "Severe", pothole_count
    else:
        return "Critical", pothole_count

def get_severity_color(severity):
    """Return color code for severity level"""
    colors = {
        "None": "#28a745",
        "Minor": "#ffc107",
        "Moderate": "#fd7e14",
        "Severe": "#dc3545",
        "Critical": "#6f42c1"
    }
    return colors.get(severity, "#6c757d")
