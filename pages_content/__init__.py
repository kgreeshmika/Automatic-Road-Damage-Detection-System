"""
This file makes pages_content a proper Python package
"""

from . import (
    home,
    image_detection,
    map_view,
    citizen_reporting,
    my_complaints,
    admin_login,
    dashboard,
    detection_history,
    citizen_reports_admin,
    update_status
)

__all__ = [
    'home',
    'image_detection',
    'map_view',
    'citizen_reporting',
    'my_complaints',
    'admin_login',
    'dashboard',
    'detection_history',
    'citizen_reports_admin',
    'update_status'
]
