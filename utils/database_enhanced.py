"""
Enhanced database operations with complaint tracking
"""
import sqlite3
from datetime import datetime
from pathlib import Path

DATABASE_PATH = Path(__file__).parent.parent / "pothole_detection.db"

def init_database():
    """Initialize the SQLite database with enhanced schema"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Main detections table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            uploaded_image TEXT NOT NULL,
            detected_image TEXT NOT NULL,
            number_of_potholes INTEGER NOT NULL,
            severity TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            latitude REAL,
            longitude REAL,
            address TEXT,
            reported_by TEXT DEFAULT 'System',
            notes TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Citizen reports table with complaint tracking
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citizen_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT UNIQUE NOT NULL,
            reporter_name TEXT NOT NULL,
            reporter_email TEXT,
            reporter_phone TEXT,
            location_address TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            description TEXT,
            image_path TEXT,
            priority TEXT DEFAULT 'Medium',
            status TEXT DEFAULT 'Pending',
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Repair history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repair_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id TEXT NOT NULL,
            old_status TEXT NOT NULL,
            new_status TEXT NOT NULL,
            updated_by TEXT DEFAULT 'Admin',
            notes TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def generate_complaint_id():
    """Generate unique complaint ID"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"CMP{timestamp}"

def save_citizen_report(reporter_name, reporter_email, reporter_phone,
                        location_address, description, image_path=None,
                        latitude=None, longitude=None, priority='Medium'):
    """Save a citizen report with complaint ID"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    complaint_id = generate_complaint_id()

    cursor.execute("""
        INSERT INTO citizen_reports
        (complaint_id, reporter_name, reporter_email, reporter_phone, location_address,
         latitude, longitude, description, image_path, priority)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (complaint_id, reporter_name, reporter_email, reporter_phone, location_address,
          latitude, longitude, description, image_path, priority))

    conn.commit()
    conn.close()

    return complaint_id

def get_all_citizen_reports():
    """Retrieve all citizen reports"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, complaint_id, reporter_name, reporter_email, reporter_phone,
               location_address, latitude, longitude, description,
               image_path, priority, status, timestamp
        FROM citizen_reports
        ORDER BY timestamp DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return results

def get_reports_by_email(email):
    """Get all reports submitted by a specific email"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, complaint_id, reporter_name, location_address,
               description, image_path, priority, status, timestamp
        FROM citizen_reports
        WHERE reporter_email = ?
        ORDER BY timestamp DESC
    """, (email,))

    results = cursor.fetchall()
    conn.close()

    return results

def get_report_by_complaint_id(complaint_id):
    """Get report by complaint ID"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, complaint_id, reporter_name, reporter_email, location_address,
               description, image_path, priority, status, timestamp
        FROM citizen_reports
        WHERE complaint_id = ?
    """, (complaint_id,))

    result = cursor.fetchone()
    conn.close()

    return result

def update_complaint_status(complaint_id, new_status, updated_by='Admin', notes=None):
    """Update complaint status and log the change"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Get old status
    cursor.execute("SELECT status FROM citizen_reports WHERE complaint_id = ?", (complaint_id,))
    result = cursor.fetchone()

    if result:
        old_status = result[0]

        # Update status
        cursor.execute("""
            UPDATE citizen_reports
            SET status = ?
            WHERE complaint_id = ?
        """, (new_status, complaint_id))

        # Log the change
        cursor.execute("""
            INSERT INTO repair_history (complaint_id, old_status, new_status, updated_by, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (complaint_id, old_status, new_status, updated_by, notes))

        conn.commit()

    conn.close()

def get_complaint_history(complaint_id):
    """Return empty history for citizen complaints."""
    return []

    cursor.execute("""
        SELECT old_status, new_status, updated_by, notes, timestamp
        FROM repair_history
        WHERE complaint_id = ?
        ORDER BY timestamp DESC
    """, (complaint_id,))

    results = cursor.fetchall()
    conn.close()

    return results

def get_statistics():
    """Get overall statistics"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    stats = {}

    # Total complaints
    cursor.execute("SELECT COUNT(*) FROM citizen_reports")
    stats['total_complaints'] = cursor.fetchone()[0] or 0

    # Pending complaints
    cursor.execute("SELECT COUNT(*) FROM citizen_reports WHERE status = 'Pending'")
    stats['pending'] = cursor.fetchone()[0] or 0

    # In Progress complaints
    cursor.execute("SELECT COUNT(*) FROM citizen_reports WHERE status = 'In Progress'")
    stats['in_progress'] = cursor.fetchone()[0] or 0

    # Resolved complaints
    cursor.execute("SELECT COUNT(*) FROM citizen_reports WHERE status = 'Resolved'")
    stats['resolved'] = cursor.fetchone()[0] or 0

    # Total detections
    cursor.execute("SELECT COUNT(*) FROM detections")
    stats['total_detections'] = cursor.fetchone()[0] or 0

    conn.close()

    return stats

def save_detection(uploaded_image, detected_image, number_of_potholes, severity,
                   latitude=None, longitude=None, address=None, reported_by='System', notes=None):
    """Save detection result to database"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO detections
        (uploaded_image, detected_image, number_of_potholes, severity, status,
         latitude, longitude, address, reported_by, notes)
        VALUES (?, ?, ?, ?, 'Pending', ?, ?, ?, ?, ?)
    """, (uploaded_image, detected_image, number_of_potholes, severity,
          latitude, longitude, address, reported_by, notes))

    conn.commit()
    detection_id = cursor.lastrowid
    conn.close()

    return detection_id

def get_all_detections():
    """Retrieve all detection records"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, uploaded_image, detected_image, number_of_potholes,
               severity, status, timestamp, latitude, longitude, address, reported_by
        FROM detections
        ORDER BY timestamp DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return results

def delete_detection(detection_id):
    """Delete a detection record"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM detections WHERE id = ?", (detection_id,))

        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error deleting detection: {e}")
        return False

def delete_citizen_report(report_id):
    """Delete a citizen report"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()

        cursor.execute("DELETE FROM citizen_reports WHERE id = ?", (report_id,))

        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error deleting citizen report: {e}")
        return False
