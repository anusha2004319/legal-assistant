"""
Export and reporting module
Generates PDF, JSON, and DOCX reports
"""
import json
from pathlib import Path
from typing import Dict, List, Optional
import logging
from datetime import datetime

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    reportlab = True
except ImportError:
    reportlab = None
    Table = None
    TableStyle = None
    SimpleDocTemplate = None
    colors = None
    inch = None

try:
    from docx import Document as DocxDocument
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
except ImportError:
    DocxDocument = None

from config import EXPORTS_DIR
from utils.logger import audit_logger

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generates contract analysis reports in multiple formats"""

    def __init__(self):
        self.exports_dir = EXPORTS_DIR
        self.exports_dir.mkdir(parents=True, exist_ok=True)

    def generate_report(
        self,
        analysis_data: Dict,
        risk_assessment: Dict,
        export_format: str = "pdf",
        filename: Optional[str] = None
    ) -> Path:
        """
        Generate comprehensive report
        
        Args:
            analysis_data: Contract analysis results
            risk_assessment: Risk assessment results
            export_format: Format for export (pdf, json, docx, txt)
            filename: Optional custom filename
            
        Returns:
            Path to generated report
        """
        filename = filename or f"contract_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        if export_format == "pdf":
            return self._generate_pdf_report(analysis_data, risk_assessment, filename)
        elif export_format == "json":
            return self._generate_json_report(analysis_data, risk_assessment, filename)
        elif export_format == "docx":
            return self._generate_docx_report(analysis_data, risk_assessment, filename)
        elif export_format == "txt":
            return self._generate_txt_report(analysis_data, risk_assessment, filename)
        else:
            raise ValueError(f"Unsupported export format: {export_format}")

    def _generate_pdf_report(
        self,
        analysis_data: Dict,
        risk_assessment: Dict,
        filename: str
    ) -> Path:
        """Generate PDF report"""
        if not reportlab:
            raise ImportError("reportlab not installed: pip install reportlab")

        filepath = self.exports_dir / f"{filename}.pdf"

        try:
            doc = SimpleDocTemplate(str(filepath), pagesize=A4)
            story = []

            # Styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#1a1a1a'),
                spaceAfter=12,
                alignment=1
            )

            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontSize=14,
                textColor=colors.HexColor('#333333'),
                spaceAfter=10
            )

            # Title
            story.append(Paragraph("CONTRACT ANALYSIS REPORT", title_style))
            story.append(Spacer(1, 0.2 * inch))

            # Executive Summary
            story.append(Paragraph("Executive Summary", heading_style))
            summary_text = f"""
            <b>Contract Type:</b> {analysis_data.get('contract_type', 'Unknown')}<br/>
            <b>Overall Risk Score:</b> {risk_assessment.get('summary', {}).get('overall_risk_score', 'N/A')}/100<br/>
            <b>Risk Level:</b> {risk_assessment.get('summary', {}).get('overall_risk_level', 'Unknown')}<br/>
            <b>Analysis Date:</b> {risk_assessment.get('summary', {}).get('analysis_date', 'N/A')}<br/>
            """
            story.append(Paragraph(summary_text, styles['Normal']))
            story.append(Spacer(1, 0.2 * inch))

            # Risk Summary
            story.append(Paragraph("Risk Summary", heading_style))
            risk_summary_data = self._create_risk_summary_table(risk_assessment)
            story.append(risk_summary_data)
            story.append(Spacer(1, 0.2 * inch))

            # Key Findings
            story.append(Paragraph("Key Findings", heading_style))
            findings = self._format_findings(analysis_data, risk_assessment)
            story.append(Paragraph(findings, styles['Normal']))
            story.append(Spacer(1, 0.2 * inch))

            # Page break for detailed analysis
            story.append(PageBreak())

            # Detailed Analysis
            story.append(Paragraph("Detailed Analysis", heading_style))

            # Clauses
            story.append(Paragraph("Identified Clauses", styles['Heading3']))
            clauses_data = self._create_clauses_table(analysis_data.get('clauses', [])[:10])
            story.append(clauses_data)
            story.append(Spacer(1, 0.1 * inch))

            # Unfavorable Clauses
            unfavorable = risk_assessment.get('unfavorable_clauses', [])
            if unfavorable:
                story.append(PageBreak())
                story.append(Paragraph("Unfavorable Clauses", heading_style))
                for clause in unfavorable[:5]:
                    clause_text = f"""
                    <b>Category:</b> {clause.get('category')}<br/>
                    <b>Issue:</b> {clause.get('unfavorable_aspect')}<br/>
                    <b>Text:</b> {clause.get('text')[:200]}...<br/>
                    """
                    story.append(Paragraph(clause_text, styles['Normal']))
                    story.append(Spacer(1, 0.1 * inch))

            # Recommendations
            story.append(PageBreak())
            story.append(Paragraph("Recommendations", heading_style))
            recommendations = risk_assessment.get('recommendations', [])
            for rec in recommendations:
                story.append(Paragraph(f"• {rec}", styles['Normal']))
            story.append(Spacer(1, 0.1 * inch))

            # Build PDF
            doc.build(story)
            logger.info(f"PDF report generated: {filepath}")

            # Log export
            file_size_kb = filepath.stat().st_size / 1024
            audit_logger.log_export("", "pdf", file_size_kb)

            return filepath

        except Exception as e:
            logger.error(f"Error generating PDF report: {e}")
            raise

    def _generate_json_report(
        self,
        analysis_data: Dict,
        risk_assessment: Dict,
        filename: str
    ) -> Path:
        """Generate JSON report"""
        filepath = self.exports_dir / f"{filename}.json"

        try:
            report = {
                "metadata": {
                    "report_type": "Contract Analysis Report",
                    "generated_at": datetime.now().isoformat(),
                    "version": "1.0"
                },
                "analysis": analysis_data,
                "risk_assessment": risk_assessment,
                "export_format": "json"
            }

            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)

            logger.info(f"JSON report generated: {filepath}")

            # Log export
            file_size_kb = filepath.stat().st_size / 1024
            audit_logger.log_export("", "json", file_size_kb)

            return filepath

        except Exception as e:
            logger.error(f"Error generating JSON report: {e}")
            raise

    def _generate_docx_report(
        self,
        analysis_data: Dict,
        risk_assessment: Dict,
        filename: str
    ) -> Path:
        """Generate DOCX report"""
        if not DocxDocument:
            raise ImportError("python-docx not installed: pip install python-docx")

        filepath = self.exports_dir / f"{filename}.docx"

        try:
            doc = DocxDocument()

            # Title
            title = doc.add_heading('CONTRACT ANALYSIS REPORT', 0)
            title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

            # Summary Table
            doc.add_heading('Executive Summary', level=1)
            summary_table = doc.add_table(rows=5, cols=2)
            summary_table.style = 'Light Grid Accent 1'

            summary_data = [
                ("Contract Type", analysis_data.get('contract_type', 'Unknown')),
                ("Risk Score", f"{risk_assessment.get('summary', {}).get('overall_risk_score', 'N/A')}/100"),
                ("Risk Level", risk_assessment.get('summary', {}).get('overall_risk_level', 'Unknown')),
                ("Date", risk_assessment.get('summary', {}).get('analysis_date', 'N/A')),
                ("Words", f"{analysis_data.get('word_count', 0)}")
            ]

            for row_idx, (label, value) in enumerate(summary_data):
                summary_table.rows[row_idx].cells[0].text = label
                summary_table.rows[row_idx].cells[1].text = str(value)

            # Key Findings
            doc.add_heading('Key Findings', level=1)
            entities = analysis_data.get('entities', {})
            doc.add_paragraph(f"Parties: {', '.join(entities.get('parties', ['Not specified']))}")
            doc.add_paragraph(f"Jurisdiction: {', '.join(entities.get('jurisdiction', ['Not specified']))}")
            doc.add_paragraph(f"Key Amounts: {', '.join(entities.get('amounts', ['None']))}")

            # Clauses
            doc.add_heading('Identified Clauses', level=2)
            for clause in analysis_data.get('clauses', [])[:10]:
                doc.add_paragraph(
                    f"{clause.get('category').upper()}: {clause.get('text')[:100]}...",
                    style='List Bullet'
                )

            # Unfavorable Clauses
            unfavorable = risk_assessment.get('unfavorable_clauses', [])
            if unfavorable:
                doc.add_page_break()
                doc.add_heading('Unfavorable Clauses Identified', level=1)
                for clause in unfavorable[:5]:
                    doc.add_heading(clause.get('unfavorable_aspect'), level=2)
                    doc.add_paragraph(f"Category: {clause.get('category')}")
                    doc.add_paragraph(f"Text: {clause.get('text')}")
                    doc.add_paragraph("")

            # Recommendations
            doc.add_page_break()
            doc.add_heading('Recommendations', level=1)
            for rec in risk_assessment.get('recommendations', []):
                doc.add_paragraph(rec, style='List Bullet')

            doc.save(filepath)
            logger.info(f"DOCX report generated: {filepath}")

            # Log export
            file_size_kb = filepath.stat().st_size / 1024
            audit_logger.log_export("", "docx", file_size_kb)

            return filepath

        except Exception as e:
            logger.error(f"Error generating DOCX report: {e}")
            raise

    def _generate_txt_report(
        self,
        analysis_data: Dict,
        risk_assessment: Dict,
        filename: str
    ) -> Path:
        """Generate text report"""
        filepath = self.exports_dir / f"{filename}.txt"

        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("=" * 80 + "\n")
                f.write("CONTRACT ANALYSIS REPORT\n")
                f.write("=" * 80 + "\n\n")

                # Summary
                f.write("EXECUTIVE SUMMARY\n")
                f.write("-" * 40 + "\n")
                f.write(f"Contract Type: {analysis_data.get('contract_type')}\n")
                f.write(f"Risk Score: {risk_assessment.get('summary', {}).get('overall_risk_score')}/100\n")
                f.write(f"Risk Level: {risk_assessment.get('summary', {}).get('overall_risk_level')}\n")
                f.write(f"Generated: {risk_assessment.get('summary', {}).get('analysis_date')}\n\n")

                # Entities
                f.write("IDENTIFIED PARTIES & DETAILS\n")
                f.write("-" * 40 + "\n")
                entities = analysis_data.get('entities', {})
                for entity_type, values in entities.items():
                    if values:
                        f.write(f"{entity_type.upper()}: {', '.join(str(v) for v in values)}\n")
                f.write("\n")

                # Clauses
                f.write("IDENTIFIED CLAUSES\n")
                f.write("-" * 40 + "\n")
                for clause in analysis_data.get('clauses', [])[:15]:
                    f.write(f"[{clause.get('category').upper()}] {clause.get('text')}\n\n")

                # Unfavorable
                f.write("\nUNFAVORABLE CLAUSES\n")
                f.write("-" * 40 + "\n")
                for clause in risk_assessment.get('unfavorable_clauses', [])[:5]:
                    f.write(f"Issue: {clause.get('unfavorable_aspect')}\n")
                    f.write(f"Text: {clause.get('text')}\n\n")

                # Recommendations
                f.write("\nRECOMMENDATIONS\n")
                f.write("-" * 40 + "\n")
                for rec in risk_assessment.get('recommendations', []):
                    f.write(f"• {rec}\n")
                f.write("\n")

            logger.info(f"TXT report generated: {filepath}")

            # Log export
            file_size_kb = filepath.stat().st_size / 1024
            audit_logger.log_export("", "txt", file_size_kb)

            return filepath

        except Exception as e:
            logger.error(f"Error generating TXT report: {e}")
            raise

    @staticmethod
    def _create_risk_summary_table(risk_assessment: Dict) -> "Table":
        """Create risk summary table"""
        data = [
            ["Risk Metric", "Value"],
            ["Overall Score", f"{risk_assessment.get('summary', {}).get('overall_risk_score')}/100"],
            ["Risk Level", risk_assessment.get('summary', {}).get('overall_risk_level')],
            ["High-Risk Terms", str(len(risk_assessment.get('unfavorable_clauses', [])))],
        ]

        table = Table(data, colWidths=[3 * inch, 3 * inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))

        return table

    @staticmethod
    def _create_clauses_table(clauses: List[Dict]) -> "Table":
        """Create clauses table"""
        data = [["Category", "Text (Summary)"]]

        for clause in clauses:
            text_summary = clause.get('text', '')[:80] + "..."
            data.append([clause.get('category', 'Unknown'), text_summary])

        table = Table(data, colWidths=[1.5 * inch, 5 * inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey])
        ]))

        return table

    @staticmethod
    def _format_findings(analysis_data: Dict, risk_assessment: Dict) -> str:
        """Format key findings"""
        findings = f"""
        <b>Contract Analysis Summary:</b><br/>
        This {analysis_data.get('contract_type')} contract contains {len(analysis_data.get('clauses', []))} 
        identified clauses across {len(set(c.get('category') for c in analysis_data.get('clauses', [])))} categories.<br/>
        <br/>
        <b>Key Metrics:</b><br/>
        • Total Words: {analysis_data.get('word_count', 'N/A')}<br/>
        • Clauses Identified: {len(analysis_data.get('clauses', []))}<br/>
        • Ambiguities Detected: {len(analysis_data.get('ambiguities', []))}<br/>
        • Obligations Identified: {len(analysis_data.get('obligations', []))}<br/>
        • High-Risk Terms: {len([t for t in analysis_data.get('high_risk_terms', []) if t.get('risk_level') == 'HIGH'])}<br/>
        """

        return findings
