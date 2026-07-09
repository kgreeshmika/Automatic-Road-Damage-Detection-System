"""
Notification system for sending alerts
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path

class NotificationService:
    """Handle email notifications for critical detections"""

    def __init__(self, smtp_server="smtp.gmail.com", smtp_port=587,
                 sender_email=None, sender_password=None):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password

    def send_email(self, recipient_email, subject, body, attachment_path=None):
        """
        Send an email notification

        Args:
            recipient_email: Recipient's email address
            subject: Email subject
            body: Email body (HTML supported)
            attachment_path: Optional file to attach

        Returns:
            Boolean indicating success
        """
        if not self.sender_email or not self.sender_password:
            print("Email credentials not configured")
            return False

        try:
            # Create message
            message = MIMEMultipart()
            message['From'] = self.sender_email
            message['To'] = recipient_email
            message['Subject'] = subject

            # Add body
            message.attach(MIMEText(body, 'html'))

            # Add attachment if provided
            if attachment_path and Path(attachment_path).exists():
                with open(attachment_path, 'rb') as attachment:
                    part = MIMEBase('application', 'octet-stream')
                    part.set_payload(attachment.read())
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename= {Path(attachment_path).name}'
                    )
                    message.attach(part)

            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)

            return True

        except Exception as e:
            print(f"Error sending email: {e}")
            return False

    def send_critical_alert(self, detection_data, recipient_emails):
        """
        Send alert for critical pothole detection

        Args:
            detection_data: Dictionary with detection information
            recipient_emails: List of email addresses to notify

        Returns:
            Boolean indicating success
        """
        subject = f"🚨 CRITICAL: Pothole Detection Alert - ID #{detection_data.get('id')}"

        body = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; }}
                .header {{ background-color: #6f42c1; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; }}
                .info-box {{ background-color: #f8f9fa; border-left: 4px solid #dc3545; padding: 15px; margin: 10px 0; }}
                .footer {{ background-color: #f0f0f0; padding: 10px; text-align: center; font-size: 12px; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🚨 Critical Pothole Detection Alert</h1>
            </div>
            <div class="content">
                <p>A critical road damage has been detected and requires immediate attention.</p>

                <div class="info-box">
                    <h3>Detection Details:</h3>
                    <ul>
                        <li><strong>Detection ID:</strong> {detection_data.get('id', 'N/A')}</li>
                        <li><strong>Number of Potholes:</strong> {detection_data.get('number_of_potholes', 0)}</li>
                        <li><strong>Severity:</strong> <span style="color: #6f42c1; font-weight: bold;">{detection_data.get('severity', 'N/A')}</span></li>
                        <li><strong>Status:</strong> {detection_data.get('status', 'Pending')}</li>
                        <li><strong>Location:</strong> {detection_data.get('address', 'Not specified')}</li>
                        <li><strong>Detected At:</strong> {detection_data.get('timestamp', 'N/A')}</li>
                    </ul>
                </div>

                <p><strong>Action Required:</strong> Please review this detection and take appropriate action.</p>
            </div>
            <div class="footer">
                <p>AI-Powered Road Damage Detection System</p>
                <p>This is an automated notification. Please do not reply to this email.</p>
            </div>
        </body>
        </html>
        """

        success = True
        for email in recipient_emails:
            if not self.send_email(email, subject, body):
                success = False

        return success

    def send_status_update(self, detection_data, recipient_email):
        """
        Send notification when detection status is updated

        Args:
            detection_data: Dictionary with detection information
            recipient_email: Email address to notify

        Returns:
            Boolean indicating success
        """
        subject = f"Status Update: Detection #{detection_data.get('id')}"

        body = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; }}
                .header {{ background-color: #667eea; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; }}
                .status-box {{ background-color: #e7f3ff; border-left: 4px solid #667eea; padding: 15px; margin: 10px 0; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>Detection Status Updated</h1>
            </div>
            <div class="content">
                <p>The status of detection #{detection_data.get('id')} has been updated.</p>

                <div class="status-box">
                    <p><strong>New Status:</strong> {detection_data.get('status', 'N/A')}</p>
                    <p><strong>Location:</strong> {detection_data.get('address', 'Not specified')}</p>
                    <p><strong>Updated At:</strong> {detection_data.get('timestamp', 'N/A')}</p>
                </div>
            </div>
        </body>
        </html>
        """

        return self.send_email(recipient_email, subject, body)

    def send_weekly_summary(self, statistics, recipient_emails):
        """
        Send weekly summary report

        Args:
            statistics: Dictionary with statistics
            recipient_emails: List of email addresses

        Returns:
            Boolean indicating success
        """
        subject = "📊 Weekly Road Damage Detection Summary"

        body = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; }}
                .header {{ background-color: #764ba2; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; }}
                .stats-table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                .stats-table th {{ background-color: #667eea; color: white; padding: 12px; text-align: left; }}
                .stats-table td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>📊 Weekly Summary Report</h1>
            </div>
            <div class="content">
                <p>Here's your weekly summary of road damage detections:</p>

                <table class="stats-table">
                    <tr>
                        <th>Metric</th>
                        <th>Count</th>
                    </tr>
                    <tr>
                        <td>Total Detections</td>
                        <td>{statistics.get('total_detections', 0)}</td>
                    </tr>
                    <tr>
                        <td>Total Potholes</td>
                        <td>{statistics.get('total_potholes', 0)}</td>
                    </tr>
                    <tr>
                        <td>Resolved</td>
                        <td>{statistics.get('resolved_potholes', 0)}</td>
                    </tr>
                    <tr>
                        <td>Pending</td>
                        <td>{statistics.get('pending_potholes', 0)}</td>
                    </tr>
                    <tr>
                        <td>Critical Cases</td>
                        <td>{statistics.get('critical_count', 0)}</td>
                    </tr>
                </table>

                <p>Keep up the great work in maintaining road safety!</p>
            </div>
        </body>
        </html>
        """

        success = True
        for email in recipient_emails:
            if not self.send_email(email, subject, body):
                success = False

        return success


# In-app notification system (for Streamlit)
class InAppNotifications:
    """Manage in-app notifications"""

    @staticmethod
    def show_critical_alert(detection_id, severity, pothole_count):
        """Display critical alert in the app"""
        import streamlit as st
        st.error(f"""
        🚨 **CRITICAL DETECTION ALERT**

        - Detection ID: #{detection_id}
        - Severity: {severity}
        - Potholes: {pothole_count}

        Immediate attention required!
        """)

    @staticmethod
    def show_success(message):
        """Display success notification"""
        import streamlit as st
        st.success(f"✅ {message}")

    @staticmethod
    def show_warning(message):
        """Display warning notification"""
        import streamlit as st
        st.warning(f"⚠️ {message}")

    @staticmethod
    def show_info(message):
        """Display info notification"""
        import streamlit as st
        st.info(f"ℹ️ {message}")
