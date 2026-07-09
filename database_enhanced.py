"""
Enhanced database operations with additional features
"""
import sqlite3
from datetime import datetime
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "pothole_detection.db"

def init_database():
    """Initialize the SQLite database with enhanced schema"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Main detections table with enhanced fields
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

    # Create citizen reports table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citizen_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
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

    # Create repair history table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repair_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            complaint_id INTEGER NOT NULL,
            old_status TEXT NOT NULL,
            new_status TEXT NOT NULL,
            updated_by TEXT DEFAULT 'Admin',
            notes TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (complaint_id) REFERENCES citizen_reports(id)
        )
    """)

    conn.commit()
    conn.close()

def save_detection(uploaded_image, detected_image, number_of_potholes, severity,
                   latitude=None, longitude=None, address=None, reported_by='System', notes=None):
    """Save detection result to database with enhanced fields"""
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
    """Retrieve all detection records ordered by newest first"""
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

def get_detection_by_id(detection_id):
    """Get a specific detection by ID"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, uploaded_image, detected_image, number_of_potholes,
               severity, status, timestamp, latitude, longitude, address, reported_by, notes
        FROM detections
        WHERE id = ?
    """, (detection_id,))

    result = cursor.fetchone()
    conn.close()

    return result

def delete_detection(detection_id):
    """Delete a detection record from database"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT uploaded_image, detected_image FROM detections WHERE id = ?", (detection_id,))
    result = cursor.fetchone()

    if result:
        cursor.execute("DELETE FROM detections WHERE id = ?", (detection_id,))
        cursor.execute("DELETE FROM repair_history WHERE complaint_id = ?", (detection_id,))
        conn.commit()

    conn.close()
    return result

def update_status(detection_id, new_status, updated_by='Admin', notes=None):
    """Update the status of a detection record and log the change"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Get old status
    cursor.execute("SELECT status FROM detections WHERE id = ?", (detection_id,))
    result = cursor.fetchone()

    if result:
        old_status = result[0]

        # Update status
        cursor.execute("""
            UPDATE detections
            SET status = ?
            WHERE id = ?
        """, (new_status, detection_id))

        # Log the change in repair history
        cursor.execute("""
    INSERT INTO detection_history (complaint_id, old_status, new_status, updated_by, notes)
    VALUES (?, ?, ?, ?, ?)
""", (detection_id, old_status, new_status, updated_by, notes))

        conn.commit()

    conn.close()

def get_statistics():
    """Get detection statistics for dashboard"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Total potholes detected
    cursor.execute("SELECT SUM(number_of_potholes) FROM detections")
    total_potholes = cursor.fetchone()[0] or 0

    # Resolved potholes
    cursor.execute("SELECT SUM(number_of_potholes) FROM detections WHERE status = 'Resolved'")
    resolved_potholes = cursor.fetchone()[0] or 0

    # Pending potholes
    cursor.execute("SELECT SUM(number_of_potholes) FROM detections WHERE status = 'Pending'")
    pending_potholes = cursor.fetchone()[0] or 0

    # Under inspection
    cursor.execute("SELECT SUM(number_of_potholes) FROM detections WHERE status = 'Under Inspection'")
    under_inspection = cursor.fetchone()[0] or 0

    # In progress
    cursor.execute("SELECT SUM(number_of_potholes) FROM detections WHERE status = 'Repair in Progress'")
    in_progress = cursor.fetchone()[0] or 0

    # Total detections
    cursor.execute("SELECT COUNT(*) FROM detections")
    total_detections = cursor.fetchone()[0] or 0

    # Critical count
    cursor.execute("SELECT COUNT(*) FROM detections WHERE severity = 'Critical'")
    critical_count = cursor.fetchone()[0] or 0

    conn.close()

    return {
        'total_potholes': total_potholes,
        'resolved_potholes': resolved_potholes,
        'pending_potholes': pending_potholes,
        'under_inspection': under_inspection,
        'in_progress': in_progress,
        'total_detections': total_detections,
        'critical_count': critical_count
    }

def get_severity_distribution():
    """Get count of detections by severity"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT severity, COUNT(*) as count
        FROM detections
        GROUP BY severity
    """)

    results = dict(cursor.fetchall())
    conn.close()

    return results

def get_status_distribution():
    """Get count of detections by status"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT status, COUNT(*) as count
        FROM detections
        GROUP BY status
    """)

    results = dict(cursor.fetchall())
    conn.close()

    return results

def save_citizen_report(reporter_name, reporter_email, reporter_phone,
                        location_address, description, image_path=None,
                        latitude=None, longitude=None, priority='Medium'):
    """Save a citizen report to database"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO citizen_reports
        (reporter_name, reporter_email, reporter_phone, location_address,
         latitude, longitude, description, image_path, priority)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (reporter_name, reporter_email, reporter_phone, location_address,
          latitude, longitude, description, image_path, priority))

    conn.commit()
    report_id = cursor.lastrowid
    conn.close()

    return report_id

def get_all_citizen_reports():
    """Get all citizen reports"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, reporter_name, reporter_email, reporter_phone,
               location_address, latitude, longitude, description,
               image_path, priority, status, timestamp
        FROM citizen_reports
        ORDER BY timestamp DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return results

def get_repair_history(detection_id):
    """Get repair history for a specific detection"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, old_status, new_status, updated_by, notes, timestamp
    FROM repair_history
    WHERE complaint_id = ?
    ORDER BY timestamp DESC
""", (detection_id,))

    results = cursor.fetchall()
    conn.close()

    return results

def get_detections_by_date_range(start_date, end_date):
    """Get detections within a date range"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, uploaded_image, detected_image, number_of_potholes,
               severity, status, timestamp
        FROM detections
        WHERE DATE(timestamp) BETWEEN ? AND ?
        ORDER BY timestamp DESC
    """, (start_date, end_date))

    results = cursor.fetchall()
    conn.close()

    return results

def search_detections(severity=None, status=None, min_potholes=None):
    """Search detections with filters"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    query = "SELECT * FROM detections WHERE 1=1"
    params = []

    if severity:
        query += " AND severity = ?"
        params.append(severity)

    if status:
        query += " AND status = ?"
        params.append(status)

    if min_potholes:
        query += " AND number_of_potholes >= ?"
        params.append(min_potholes)

    query += " ORDER BY timestamp DESC"

    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()

    return results

def update_citizen_report_status(report_id, new_status):
    """Update the status of a citizen report"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE citizen_reports
        SET status = ?
        WHERE id = ?
    """, (new_status, report_id))

    conn.commit()
    conn.close()
