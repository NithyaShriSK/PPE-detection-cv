from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from datetime import datetime
import pandas as pd
from typing import Dict, List
from backend.models import ReportData


class ReportService:
    @staticmethod
    def generate_pdf_report(report_data: ReportData, output_path: str):
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []

        # Title
        title = Paragraph("SafeVision AI - PPE Compliance Report", styles["Title"])
        story.append(title)
        story.append(Spacer(1, 0.2 * inch))

        # Company and Date
        company_info = f"<b>Company:</b> {report_data.company_name}<br/><b>Date:</b> {report_data.date}"
        company_para = Paragraph(company_info, styles["Normal"])
        story.append(company_para)
        story.append(Spacer(1, 0.2 * inch))

        # Compliance Summary
        compliance_text = f"<b>Overall Compliance:</b> {report_data.compliance_percentage}%"
        compliance_para = Paragraph(compliance_text, styles["Heading2"])
        story.append(compliance_para)
        story.append(Spacer(1, 0.1 * inch))

        # Violation Summary Table
        violation_data = [["Violation Type", "Count"]]
        for violation, count in report_data.violation_summary.items():
            violation_data.append([violation.capitalize(), str(count)])
        
        violation_table = Table(violation_data)
        violation_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(violation_table)
        story.append(Spacer(1, 0.3 * inch))

        # Worker Summary Table
        worker_data = [["Worker ID", "Compliance", "Status", "Risk Level"]]
        for worker in report_data.worker_summary:
            worker_data.append([
                worker.get("worker_id", "N/A"),
                f"{worker.get('compliance_score', 0)}%",
                worker.get("safety_status", "N/A").capitalize(),
                worker.get("risk_level", "N/A").capitalize()
            ])
        
        worker_table = Table(worker_data)
        worker_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(worker_table)
        story.append(Spacer(1, 0.3 * inch))

        # Recommendations
        recommendations_title = Paragraph("Recommendations", styles["Heading2"])
        story.append(recommendations_title)
        story.append(Spacer(1, 0.1 * inch))

        for i, recommendation in enumerate(report_data.recommendations, 1):
            rec_para = Paragraph(f"{i}. {recommendation}", styles["Normal"])
            story.append(rec_para)

        doc.build(story)

    @staticmethod
    def generate_csv_report(report_data: ReportData, output_path: str):
        # Create worker summary DataFrame
        worker_data = []
        for worker in report_data.worker_summary:
            worker_data.append({
                "Worker ID": worker.get("worker_id", "N/A"),
                "Compliance Score": worker.get("compliance_score", 0),
                "Safety Status": worker.get("safety_status", "N/A"),
                "Risk Level": worker.get("risk_level", "N/A"),
                "Helmet": worker.get("compliance", {}).get("helmet", False),
                "Vest": worker.get("compliance", {}).get("vest", False),
                "Mask": worker.get("compliance", {}).get("mask", False),
                "Gloves": worker.get("compliance", {}).get("gloves", False),
                "Goggles": worker.get("compliance", {}).get("goggles", False)
            })
        
        df = pd.DataFrame(worker_data)
        df.to_csv(output_path, index=False)


report_service = ReportService()
