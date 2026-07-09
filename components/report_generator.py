"""
PDF Report Generation Module
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
from pathlib import Path
import io

def generate_detection_report(detection_data, output_path=None):
    """
    Generate a PDF report for a single detection

    Args:
        detection_data: Dictionary containing detection information
        output_path: Path to save the PDF (if None, returns BytesIO object)

    Returns:
        Path to saved PDF or BytesIO object
    """
    if output_path is None:
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
    else:
        doc = SimpleDocTemplate(output_path, pagesize=letter)

    # Container for the 'Flowable' objects
    elements = []

    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER
    )

    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#667eea'),
        spaceAfter=12
    )

    # Title
    title = Paragraph("Road Damage Detection Report", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))

    # Report metadata
    report_date = datetime.now().strftime("%B %d, %Y %I:%M %p")
    metadata = Paragraph(f"<b>Report Generated:</b> {report_date}", styles['Normal'])
    elements.append(metadata)
    elements.append(Spacer(1, 0.3*inch))

    # Detection Information
    elements.append(Paragraph("Detection Information", heading_style))

    detection_info = [
        ['Detection ID:', str(detection_data.get('id', 'N/A'))],
        ['Number of Potholes:', str(detection_data.get('number_of_potholes', 0))],
        ['Severity Level:', detection_data.get('severity', 'N/A')],
        ['Status:', detection_data.get('status', 'Pending')],
        ['Detection Date:', detection_data.get('timestamp', 'N/A')],
        ['Reported By:', detection_data.get('reported_by', 'System')],
    ]

    if detection_data.get('address'):
        detection_info.append(['Location:', detection_data.get('address')])

    if detection_data.get('latitude') and detection_data.get('longitude'):
        detection_info.append(['Coordinates:',
                              f"{detection_data.get('latitude')}, {detection_data.get('longitude')}"])

    info_table = Table(detection_info, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f0f0f0')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey)
    ]))

    elements.append(info_table)
    elements.append(Spacer(1, 0.3*inch))

    # Images section
    elements.append(Paragraph("Detection Images", heading_style))

    # Add images if they exist
    if detection_data.get('uploaded_image') and Path(detection_data['uploaded_image']).exists():
        elements.append(Paragraph("<b>Original Image:</b>", styles['Normal']))
        elements.append(Spacer(1, 0.1*inch))
        try:
            img = Image(detection_data['uploaded_image'], width=5*inch, height=3*inch)
            elements.append(img)
        except:
            elements.append(Paragraph("Image not available", styles['Normal']))
        elements.append(Spacer(1, 0.2*inch))

    if detection_data.get('detected_image') and Path(detection_data['detected_image']).exists():
        elements.append(Paragraph("<b>Detected Image:</b>", styles['Normal']))
        elements.append(Spacer(1, 0.1*inch))
        try:
            img = Image(detection_data['detected_image'], width=5*inch, height=3*inch)
            elements.append(img)
        except:
            elements.append(Paragraph("Image not available", styles['Normal']))
        elements.append(Spacer(1, 0.2*inch))

    # Notes section
    if detection_data.get('notes'):
        elements.append(Spacer(1, 0.2*inch))
        elements.append(Paragraph("Additional Notes", heading_style))
        elements.append(Paragraph(detection_data['notes'], styles['Normal']))

    # Footer
    elements.append(Spacer(1, 0.5*inch))
    footer_text = "AI-Powered Road Damage Detection System | Generated automatically"
    footer = Paragraph(footer_text, ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=TA_CENTER
    ))
    elements.append(footer)

    # Build PDF
    doc.build(elements)

    if output_path is None:
        buffer.seek(0)
        return buffer
    else:
        return output_path

def generate_summary_report(all_detections, statistics, output_path=None):
    """
    Generate a comprehensive summary report of all detections

    Args:
        all_detections: List of all detection records
        statistics: Dictionary containing statistics
        output_path: Path to save the PDF

    Returns:
        Path to saved PDF or BytesIO object
    """
    if output_path is None:
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
    else:
        doc = SimpleDocTemplate(output_path, pagesize=letter)

    elements = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER
    )

    # Title
    title = Paragraph("Road Damage Detection Summary Report", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2*inch))

    # Report date
    report_date = datetime.now().strftime("%B %d, %Y")
    elements.append(Paragraph(f"<b>Report Date:</b> {report_date}", styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))

    # Statistics Summary
    elements.append(Paragraph("Overall Statistics", styles['Heading2']))

    stats_data = [
        ['Metric', 'Count'],
        ['Total Detections', str(statistics.get('total_detections', 0))],
        ['Total Potholes', str(statistics.get('total_potholes', 0))],
        ['Resolved', str(statistics.get('resolved_potholes', 0))],
        ['Pending', str(statistics.get('pending_potholes', 0))],
        ['Critical Cases', str(statistics.get('critical_count', 0))],
    ]

    stats_table = Table(stats_data, colWidths=[3*inch, 2*inch])
    stats_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))

    elements.append(stats_table)
    elements.append(Spacer(1, 0.4*inch))

    # Recent Detections
    elements.append(Paragraph("Recent Detections", styles['Heading2']))
    elements.append(Spacer(1, 0.1*inch))

    if all_detections:
        detection_data = [['ID', 'Potholes', 'Severity', 'Status', 'Date']]

        for detection in all_detections[:10]:  # Show only first 10
            detection_data.append([
                str(detection[0]),
                str(detection[3]),
                detection[4],
                detection[5],
                detection[6][:10] if len(detection[6]) > 10 else detection[6]
            ])

        detection_table = Table(detection_data, colWidths=[0.7*inch, 1*inch, 1.2*inch, 1.5*inch, 1.5*inch])
        detection_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#764ba2')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))

        elements.append(detection_table)
    else:
        elements.append(Paragraph("No detections available.", styles['Normal']))

    # Footer
    elements.append(Spacer(1, 0.5*inch))
    footer = Paragraph(
        "AI-Powered Road Damage Detection System | MCA Final Year Project",
        ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8,
                      textColor=colors.grey, alignment=TA_CENTER)
    )
    elements.append(footer)

    # Build PDF
    doc.build(elements)

    if output_path is None:
        buffer.seek(0)
        return buffer
    else:
        return output_path
