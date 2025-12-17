from PyQt6.QtWidgets import QApplication
from Apruvet_Model.AdminModel import AdminModel
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication
from Apruvet_Model.LoginModel import LoginModel
from Apruvet_Views.LoginView import LoginWindow
from Apruvet_Model.AdminModel import AdminModel

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import os

class AdminController:
    def __init__(self, model=None):
        self.model = model or AdminModel()
        if self.model:
            self.model.connect()

    def __del__(self):
        if hasattr(self, 'model') and self.model:
            try:
                self.model.disconnect()
            except:
                pass

    def get_dashboard_data(self):
        if not hasattr(self, 'model') or not self.model:
            return {
                'kpis': {
                    'today_appointments': 0,
                    'total_appointments': 0,
                    'pending_requests': 0,
                    'overall_success_rate': 0
                },
                'status_stats': [],
                'top_clinicians': []
            }

        try:
            data = {}
            data['kpis'] = self.model.get_dashboard_kpis()
            data['status_stats'] = self.model.get_status_distribution(days=30)
            data['top_clinicians'] = self.model.get_top_clinicians(limit=5)
            return data
        except Exception as e:
            print(f"Error: {e}")
            return {
                'kpis': {
                    'today_appointments': 0,
                    'total_appointments': 0,
                    'pending_requests': 0,
                    'overall_success_rate': 0
                },
                'status_stats': [],
                'top_clinicians': []
            }

    def get_all_staff(self):
        if not hasattr(self, 'model') or not self.model:
            return []

        try:
            return self.model.get_all_staff()
        except Exception as e:
            print(f"Error: {e}")
            return []

    def add_staff_account(self, staff_data):
        if not hasattr(self, 'model') or not self.model:
            return False, "System not initialized"

        try:
            basic_required = ['fname', 'lname', 'phone', 'role']
            for field in basic_required:
                if not staff_data.get(field):
                    return False, f"Please fill in {field.replace('_', ' ')}"

            phone = staff_data['phone']
            if not phone.isdigit() or len(phone) < 10:
                return False, "Please enter a valid phone number (at least 10 digits)"

            role = staff_data['role']

            if role == 'receptionist':
                if not staff_data.get('username'):
                    return False, "Please fill in username for receptionist"
                if not staff_data.get('password'):
                    return False, "Please fill in password for receptionist"

                if len(staff_data['password']) < 3:
                    return False, "Password must be at least 3 characters"

            elif role == 'clinician':
                if not staff_data.get('specialization'):
                    return False, "Please enter specialization for clinician"

            if self.model.check_phone_exists(staff_data['phone']):
                return False, "Phone number already exists"

            return self.model.add_staff_account(
                fname=staff_data['fname'],
                mname=staff_data.get('mname', ''),
                lname=staff_data['lname'],
                phone=staff_data['phone'],
                role=role,
                username=staff_data.get('username'),
                password=staff_data.get('password'),
                specialization=staff_data.get('specialization'),
                timeblock=staff_data.get('timeblock', 'morning')
            )
        except Exception as e:
            print(f"Error: {e}")
            return False, f"Error: {e}"

    def get_staff_by_id(self, staff_id):
        if not hasattr(self, 'model') or not self.model:
            return None

        try:
            return self.model.get_staff_by_id(staff_id)
        except Exception as e:
            print(f"Error: {e}")
            return None

    def update_staff(self, staff_data):
        if not hasattr(self, 'model') or not self.model:
            return False, "System not initialized"

        try:
            return self.model.update_staff(staff_data)
        except Exception as e:
            print(f"Error: {e}")
            return False, f"Error: {e}"

    def get_transaction_history(self):
        if not hasattr(self, 'model') or not self.model:
            return []

        try:
            return self.model.get_transaction_history()
        except Exception as e:
            print(f"Error: {e}")
            return []

    def get_appointment_details(self, appointment_id):
        if not hasattr(self, 'model') or not self.model:
            return None

        try:
            return self.model.get_appointment_details(appointment_id)
        except Exception as e:
            print(f"Error: {e}")
            return None

    def generate_monthly_report(self, month, year):
        if not hasattr(self, 'model') or not self.model:
            return False, "System not initialized"

        try:
            if not (1 <= month <= 12):
                return False, "Invalid month (must be 1-12)"

            if not (2000 <= year <= 2100):
                return False, "Invalid year (must be 2000-2100)"

            return self.model.generate_monthly_report(month, year, 'pdf')

        except Exception as e:
            print(f"Error generating report: {e}")
            return False, f"Error: {str(e)}"

    def generate_monthly_report(self, month, year):
        if not hasattr(self, 'model') or not self.model:
            return False, "System not initialized"

        try:
            if not (1 <= month <= 12):
                return False, "Invalid month (must be 1-12)"

            if not (2000 <= year <= 2100):
                return False, "Invalid year (must be 2000-2100)"

            success, result = self.model.generate_monthly_report(month, year, 'pdf')

            if not success:
                return False, result

            if isinstance(result, dict):
                return self.generate_pdf_report(result)
            else:
                return False, "Unexpected response from model"

        except Exception as e:
            print(f"Error generating report: {e}")
            return False, f"Error: {str(e)}"

    def generate_pdf_report(self, report_data):
        try:
            filename = f"Apruvet_Report_{report_data['month_name']}_{report_data['year']}.pdf"

            doc = SimpleDocTemplate(
                filename,
                pagesize=A4,
                rightMargin=72,
                leftMargin=72,
                topMargin=72,
                bottomMargin=72
            )

            elements = []

            styles = getSampleStyleSheet()

            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Title'],
                fontSize=24,
                textColor=colors.HexColor('#E53078'),
                spaceAfter=30,
                alignment=1
            )

            subtitle_style = ParagraphStyle(
                'CustomSubtitle',
                parent=styles['Heading2'],
                fontSize=18,
                textColor=colors.HexColor('#3E5FC2'),
                spaceAfter=20,
                alignment=1
            )

            section_style = ParagraphStyle(
                'SectionStyle',
                parent=styles['Heading3'],
                fontSize=14,
                textColor=colors.HexColor('#4F4F4F'),
                spaceAfter=10,
                spaceBefore=20
            )

            normal_style = styles['Normal']

            title = Paragraph(f"Apruvet Clinic Monthly Report", title_style)
            elements.append(title)

            subtitle = Paragraph(f"{report_data['month_name']} {report_data['year']}", subtitle_style)
            elements.append(subtitle)

            elements.append(Spacer(1, 10))

            elements.append(Paragraph("Appointment Statistics", section_style))
            elements.append(Spacer(1, 10))

            stats = report_data['stats']
            total = stats.get('total_appointments', 0)
            completed = stats.get('completed', 0)
            failed = stats.get('failed', 0)
            no_show = stats.get('no_show', 0)

            success_rate = round((completed / total * 100), 1) if total > 0 else 0
            no_show_rate = round((no_show / total * 100), 1) if total > 0 else 0
            failed_rate = round((failed / total * 100), 1) if total > 0 else 0

            stats_data = [
                ["Metric", "Count", "Percentage"],
                ["Showed Up", str(completed), f"{success_rate}%"],
                ["No-Show", str(no_show), f"{no_show_rate}%"],
                ["Failed", str(failed), f"{failed_rate}%"],
            ]

            stats_table = Table(stats_data, colWidths=[2.5 * inch, 1.5 * inch, 1.5 * inch])
            stats_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E53078')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))

            elements.append(stats_table)
            elements.append(Spacer(1, 15))

            total_text = f"Total Appointments: {total}"
            success_text = f"Overall Success Rate: {success_rate}%"

            footer_style = ParagraphStyle(
                'FooterStyle',
                parent=styles['Normal'],
                fontSize=12,
                textColor=colors.HexColor('#4F4F4F'),
                spaceAfter=5,
                alignment=0
            )

            elements.append(Paragraph(total_text, footer_style))
            elements.append(Paragraph(success_text, footer_style))
            elements.append(Spacer(1, 15))

            elements.append(Paragraph("Clinician Performance", section_style))
            elements.append(Spacer(1, 10))

            if report_data['clinicians']:
                clinician_data = [["Clinician", "Specialization", "Appointments", "Show-Up rate"]]
                for clinician in report_data['clinicians']:
                    clinician_data.append([
                        clinician['clinician_name'],
                        clinician['specialization'],
                        str(clinician['appointment_count']),
                        f"{clinician['success_rate']}%"
                    ])

                clinician_table = Table(clinician_data, colWidths=[2 * inch, 2 * inch, 1.5 * inch, 1 * inch])
                clinician_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3E5FC2')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
                ]))

                elements.append(clinician_table)
            else:
                elements.append(Paragraph("No clinician data available for this period.", normal_style))

            elements.append(Spacer(1, 30))

            elements.append(Paragraph("Types of Species Appointed", section_style))
            elements.append(Spacer(1, 10))

            if report_data['species']:
                species_data = [["Species", "Count", "Percentage"]]
                for species in report_data['species']:
                    species_data.append([
                        species['species'],
                        str(species['count']),
                        f"{species['percentage']}%"
                    ])

                species_table = Table(species_data, colWidths=[2 * inch, 1.5 * inch, 1.5 * inch])
                species_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27AE60')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                ]))

                elements.append(species_table)

            elements.append(Spacer(1, 30))

            elements.append(Paragraph("Percentages of Urgent Cases", section_style))
            elements.append(Spacer(1, 10))

            if report_data['priorities']:
                priority_data = [["Priority Level", "Count", "Percentage"]]
                for priority in report_data['priorities']:
                    priority_data.append([
                        priority['priority_level'],
                        str(priority['count']),
                        f"{priority['percentage']}%"
                    ])

                priority_table = Table(priority_data, colWidths=[2.5 * inch, 1.5 * inch, 1.5 * inch])
                priority_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F39C12')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                ]))

                elements.append(priority_table)

            elements.append(Spacer(1, 30))

            elements.append(Paragraph("Busiest Day of the Week", section_style))
            elements.append(Spacer(1, 10))

            if report_data['days']:
                day_data = [["Day", "Appointments"]]
                for day in report_data['days']:
                    day_data.append([
                        day['day_name'],
                        str(day['appointment_count'])
                    ])

                day_table = Table(day_data, colWidths=[2.5 * inch, 1.5 * inch])
                day_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#E53078')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
                ]))

                elements.append(day_table)

            elements.append(Spacer(1, 30))

            if report_data['frequent_visitors']:
                elements.append(Paragraph("Most Frequent Visits", section_style))
                elements.append(Spacer(1, 10))

                visitor_data = [["Pet Name", "Species", "Owner", "Visits"]]
                for visitor in report_data['frequent_visitors']:
                    visitor_data.append([
                        visitor['pet_name'],
                        visitor['species'],
                        visitor['owner_name'],
                        str(visitor['visit_count'])
                    ])

                visitor_table = Table(visitor_data, colWidths=[1.5 * inch, 1.5 * inch, 2 * inch, 1 * inch])
                visitor_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3E5FC2')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.lightgrey),
                    ('FONTSIZE', (0, 1), (-1, -1), 10),
                ]))

                elements.append(visitor_table)
                elements.append(Spacer(1, 30))

            elements.append(Spacer(1, 50))
            footer_style = ParagraphStyle(
                'FooterStyle',
                parent=styles['Normal'],
                fontSize=10,
                textColor=colors.HexColor('#7F8C8D'),
                spaceAfter=0,
                alignment=2
            )
            footer_text = Paragraph(f"Generated on: {report_data['generated_date']}", footer_style)
            elements.append(footer_text)

            doc.build(elements)

            return True, f"PDF report saved as {os.path.abspath(filename)}"

        except Exception as e:
            print(f"Error creating PDF report: {e}")
            return False, f"Error creating PDF: {str(e)}"

    def handle_logout(self, view):
        try:
            print("Edi admin logout")

            if view:
                view.close()

            app = QApplication.instance()

            for widget in app.allWidgets():
                if hasattr(widget, '__class__') and widget.__class__.__name__ == "LoginWindow":
                    widget.show()
                    widget.raise_()
                    widget.activateWindow()
                    return

        except Exception as e:
            print(e)