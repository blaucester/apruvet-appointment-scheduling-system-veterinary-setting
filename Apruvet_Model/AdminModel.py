import mysql.connector
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from datetime import datetime
import os

class AdminModel:
    def __init__(self):
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='apruvetdb'
            )
            self.cursor = self.connection.cursor(dictionary=True)
            print("Connected to database")
            return True
        except mysql.connector.Error as e:
            print(f"Connection error: {e}")
            return False

    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
        print("Disconnected from database")

    def get_dashboard_kpis(self):
        if not self.connection or not self.cursor:
            return {}

        kpis = {
            'today_appointments': 0,
            'total_appointments': 0,
            'pending_requests': 0,
            'overall_success_rate': 0
        }

        try:
            self.cursor.execute("""
                SELECT COUNT(*) as count FROM appointmentform 
                WHERE DATE(scheduled_Date) = CURDATE()
                AND status IN ('pending', 'accepted', 'success', 'failed', 'noshow')
            """)
            result = self.cursor.fetchone()
            kpis['today_appointments'] = result['count'] if result else 0

            self.cursor.execute("SELECT COUNT(*) as count FROM appointmentform WHERE status = 'pending'")
            result = self.cursor.fetchone()
            kpis['pending_requests'] = result['count'] if result else 0

            self.cursor.execute("""
                SELECT COUNT(DISTINCT clinician_ID) as count 
                FROM appointmentform 
                WHERE DATE(scheduled_Date) = CURDATE()
                AND status IN ('pending', 'accepted')
            """)
            result = self.cursor.fetchone()
            kpis['active_clinicians'] = result['count'] if result else 0

            self.cursor.execute("""
                SELECT COUNT(DISTINCT owner_ID) as count 
                FROM appointmentform 
                WHERE MONTH(scheduled_Date) = MONTH(CURDATE())
                AND YEAR(scheduled_Date) = YEAR(CURDATE())
            """)
            result = self.cursor.fetchone()
            kpis['monthly_patients'] = result['count'] if result else 0

            self.cursor.execute("""
                SELECT COUNT(*) as count FROM appointmentform 
                WHERE status IN ('pending', 'accepted', 'success', 'failed', 'noshow')
            """)
            result = self.cursor.fetchone()
            kpis['total_appointments'] = result['count'] if result else 0

            self.cursor.execute("""
                SELECT
                    COUNT(*) as total,
                    SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END) as successful
                FROM appointmentform 
                WHERE status IN ('success', 'failed', 'noshow')
            """)
            result = self.cursor.fetchone()
            if result and result['total'] and result['total'] > 0:
                kpis['overall_success_rate'] = round((result['successful'] / result['total']) * 100, 1)
            else:
                kpis['overall_success_rate'] = 0

        except mysql.connector.Error as e:
            print(f"Error getting KPIs: {e}")
            return kpis

        return kpis

    def get_status_distribution(self, days=30):
        if not self.connection or not self.cursor:
            return []

        try:
            query = """
                SELECT 
                    status,
                    COUNT(*) as count
                FROM appointmentform 
                WHERE status IN ('success', 'failed', 'noshow')
                AND scheduled_Date >= DATE_SUB(CURDATE(), INTERVAL %s DAY)
                GROUP BY status
                ORDER BY count DESC
            """

            self.cursor.execute(query, (days,))
            results = self.cursor.fetchall()

            if not results:
                return []

            total = sum(row['count'] for row in results)

            status_stats = []
            for row in results:
                status = row['status']
                count = row['count']

                if status == 'success':
                    label = 'Accepted'
                    color = 'success'
                elif status == 'failed':
                    label = 'Failed'
                    color = 'danger'
                elif status == 'noshow':
                    label = 'No-Show'
                    color = 'warning'

                else:
                    label = status.capitalize()
                    color = 'gray'

                percentage = (count / total * 100) if total > 0 else 0
                status_stats.append({
                    'status': status,
                    'label': label,
                    'count': count,
                    'percentage': round(percentage, 1),
                    'color': color
                })

            return status_stats

        except mysql.connector.Error as e:
            print(f"Error getting status distribution: {e}")
            return []

    def get_top_clinicians(self, limit=5):
        if not self.connection or not self.cursor:
            return []

        try:
            query = """
                SELECT 
                    CONCAT_WS(' ', s.FName, s.LName) as name,
                    c.specialization,
                    COUNT(af.appointmentform_ID) as appointment_count,
                    ROUND(AVG(CASE WHEN af.status = 'success' THEN 1 ELSE 0 END) * 100, 1) as success_rate
                FROM clinician c
                JOIN staff s ON c.clinician_ID = s.staff_ID
                LEFT JOIN appointmentform af ON c.clinician_ID = af.clinician_ID
                    AND af.status IN ('success', 'failed', 'noshow')
                    AND MONTH(af.scheduled_Date) = MONTH(CURDATE())
                    AND YEAR(af.scheduled_Date) = YEAR(CURDATE())
                WHERE s.is_active = 1  -- ADD THIS: Only active clinicians
                GROUP BY c.clinician_ID, s.FName, s.LName, c.specialization
                ORDER BY appointment_count DESC
                LIMIT %s
            """

            self.cursor.execute(query, (limit,))
            results = self.cursor.fetchall()

            clinicians = []
            for row in results:
                clinicians.append({
                    'name': row['name'] if row['name'] else 'Unknown',
                    'specialization': row['specialization'] if row['specialization'] else 'General',
                    'appointment_count': row['appointment_count'] if row['appointment_count'] else 0,
                    'success_rate': row['success_rate'] if row['success_rate'] else 0
                })

            return clinicians

        except mysql.connector.Error as e:
            print(f"Error getting top clinicians: {e}")
            return []

    def get_all_staff(self):
        if not self.connection or not self.cursor:
            return []

        try:
            query = """
                SELECT 
                    s.staff_ID,
                    CONCAT_WS(' ', s.FName, s.MName, s.LName) as full_name,
                    s.contact_number,
                    s.role,
                    s.date_Hired,
                    c.specialization,
                    lc.username
                FROM staff s
                LEFT JOIN clinician c ON s.staff_ID = c.clinician_ID
                LEFT JOIN login_cred lc ON s.staff_ID = lc.staff_ID
                ORDER BY s.date_Hired DESC
            """

            self.cursor.execute(query)
            results = self.cursor.fetchall()

            return results

        except mysql.connector.Error as e:
            print(f"Error getting staff: {e}")
            return []

    def add_staff_account(self, fname, mname, lname, phone, role, username=None, password=None, specialization=None,
                          timeblock='morning'):
        if not self.connection or not self.cursor:
            return False, "Database connection failed"

        try:
            self.cursor.execute("SELECT staff_ID FROM staff WHERE contact_number = %s", (phone,))
            if self.cursor.fetchone():
                return False, "Phone number already exists"

            staff_query = """
                INSERT INTO staff (FName, MName, LName, contact_number, role, date_Hired)
                VALUES (%s, %s, %s, %s, %s, CURDATE())
            """

            mname_value = mname if mname else None

            self.cursor.execute(staff_query, (
                fname,
                mname_value,
                lname,
                phone,
                role.lower()
            ))

            staff_id = self.cursor.lastrowid

            if username:
                self.cursor.execute("SELECT staff_ID FROM login_cred WHERE username = %s", (username,))
                if self.cursor.fetchone():
                    return False, "Username already exists"

                logincred_query = """
                    INSERT INTO login_cred (staff_ID, username, password)
                    VALUES (%s, %s, %s)
                """
                self.cursor.execute(logincred_query, (staff_id, username, password))

            if role.lower() == 'clinician' and specialization:
                clinician_query = """
                    INSERT INTO clinician (clinician_ID, specialization, time_block, consultation_fee)
                    VALUES (%s, %s, %s, %s)
                """
                consultation_fee = 500.00
                self.cursor.execute(clinician_query, (
                    staff_id,
                    specialization,
                    timeblock,
                    consultation_fee
                ))

            self.connection.commit()

            if role.lower() == 'receptionist':
                return True, f"Receptionist account created successfully!\nUsername: {username}"
            else:
                if username:
                    return True, f"Clinician account created successfully!\nUsername: {username}"
                else:
                    return True, f"Clinician account created successfully! (No login credentials)"

        except mysql.connector.Error as e:
            try:
                self.connection.rollback()
            except:
                pass
            print(f"Database error: {e}")
            return False, f"Database error: {e}"
        except Exception as e:
            try:
                self.connection.rollback()
            except:
                pass
            print(f"Error: {e}")
            return False, f"Error: {e}"

    def check_username_exists(self, username):
        if not self.connection or not self.cursor:
            return True

        try:
            if not username:
                return False

            self.cursor.execute("SELECT staff_ID FROM login_cred WHERE username = %s", (username,))
            result = self.cursor.fetchone()
            return result is not None
        except mysql.connector.Error as e:
            print(f"Error checking username: {e}")
            return True

    def check_phone_exists(self, phone):
        if not self.connection or not self.cursor:
            return True

        try:
            self.cursor.execute("SELECT staff_ID FROM staff WHERE contact_number = %s", (phone,))
            result = self.cursor.fetchone()
            return result is not None
        except mysql.connector.Error as e:
            print(f"Error checking phone: {e}")
            return True

    def get_staff_by_id(self, staff_id):
        if not self.connection or not self.cursor:
            return None

        try:
            query = """
                SELECT 
                    s.*,
                    c.specialization,
                    lc.username
                FROM staff s
                LEFT JOIN clinician c ON s.staff_ID = c.clinician_ID
                LEFT JOIN login_cred lc ON s.staff_ID = lc.staff_ID
                WHERE s.staff_ID = %s
            """

            self.cursor.execute(query, (staff_id,))
            result = self.cursor.fetchone()
            return result

        except mysql.connector.Error as e:
            print(f"Error getting staff by ID: {e}")
            return None

    def update_staff(self, staff_data):
        if not self.connection or not self.cursor:
            return False, "Database connection failed"

        try:
            staff_query = """
                UPDATE staff 
                SET FName = %s, MName = %s, LName = %s, 
                    contact_number = %s, is_active = %s
                WHERE staff_ID = %s
            """

            mname_value = staff_data.get('mname', '') or None

            self.cursor.execute(staff_query, (
                staff_data['fname'],
                mname_value,
                staff_data['lname'],
                staff_data['phone'],
                staff_data['is_active'],
                staff_data['staff_id']
            ))

            role = self.get_staff_role(staff_data['staff_id'])

            if role == 'clinician' and 'specialization' in staff_data:
                clinician_query = """
                    UPDATE clinician 
                    SET specialization = %s
                    WHERE clinician_ID = %s
                """
                self.cursor.execute(clinician_query, (
                    staff_data['specialization'],
                    staff_data['staff_id']
                ))
            elif role == 'receptionist':
                if 'username' in staff_data:
                    login_query = """
                        UPDATE login_cred 
                        SET username = %s
                        WHERE staff_ID = %s
                    """
                    self.cursor.execute(login_query, (
                        staff_data['username'],
                        staff_data['staff_id']
                    ))

                if 'password' in staff_data:
                    pass_query = """
                        UPDATE login_cred 
                        SET password = %s
                        WHERE staff_ID = %s
                    """
                    self.cursor.execute(pass_query, (
                        staff_data['password'],
                        staff_data['staff_id']
                    ))

            self.connection.commit()

            status_text = "active" if staff_data['is_active'] else "inactive"
            return True, f"Staff information updated. Account is now {status_text}."

        except mysql.connector.Error as e:
            self.connection.rollback()
            print(f"Error updating staff: {e}")
            return False, f"Database error: {e}"

    def get_staff_role(self, staff_id):
        try:
            self.cursor.execute("SELECT role FROM staff WHERE staff_ID = %s", (staff_id,))
            result = self.cursor.fetchone()
            return result['role'] if result else None
        except:
            return None

    def get_transaction_history(self):
        if not self.connection or not self.cursor:
            return []

        try:
            query = """
                SELECT 
                    af.appointmentform_ID,
                    DATE_FORMAT(af.creation_Date, '%Y-%m-%d') as date,
                    CONCAT_WS(' ', o.FName, o.LName) as patient_name,
                    af.status,
                    CONCAT_WS(' ', s.FName, s.LName) as receptionist_name,
                    af.concern
                FROM appointmentform af
                JOIN owner o ON af.owner_ID = o.owner_ID
                JOIN staff s ON af.receptionist_ID = s.staff_ID
                ORDER BY af.creation_Date DESC, af.appointmentform_ID DESC
                LIMIT 100
            """

            self.cursor.execute(query)
            return self.cursor.fetchall()

        except mysql.connector.Error as e:
            print(f"Error getting transaction history: {e}")
            return []

    def get_appointment_details(self, appointment_id):
        if not self.connection or not self.cursor:
            return None

        try:
            query = """
                SELECT 
                    af.appointmentform_ID,
                    DATE_FORMAT(af.creation_Date, '%Y-%m-%d') as created_date,
                    DATE_FORMAT(af.scheduled_Date, '%Y-%m-%d') as scheduled_date,
                    CONCAT_WS(' ', o.FName, o.MName, o.LName) as owner_name,
                    o.phone_number as owner_phone,
                    p.pet_name,
                    p.species,
                    p.breed,
                    p.gender,
                    DATE_FORMAT(p.date_of_birth, '%Y-%m-%d') as pet_dob,
                    af.concern,
                    af.status,
                    CONCAT_WS(' ', s_recep.FName, s_recep.LName) as receptionist_name,
                    CONCAT_WS(' ', s_clin.FName, s_clin.LName) as clinician_name,
                    c.specialization,
                    c.consultation_fee,
                    t.priority_level,
                    t.description as triage_description,
                    af.postnote
                FROM appointmentform af
                JOIN owner o ON af.owner_ID = o.owner_ID
                JOIN pet p ON af.pet_ID = p.pet_ID
                JOIN clinician c ON af.clinician_ID = c.clinician_ID
                JOIN staff s_clin ON c.clinician_ID = s_clin.staff_ID
                JOIN staff s_recep ON af.receptionist_ID = s_recep.staff_ID
                JOIN triage t ON af.triage_ID = t.triage_ID
                WHERE af.appointmentform_ID = %s
            """

            self.cursor.execute(query, (appointment_id,))
            result = self.cursor.fetchone()
            return result

        except mysql.connector.Error as e:
            print(f"Error getting appointment details: {e}")
            return None

    def generate_monthly_report(self, month, year, format_type='pdf'):
        if not self.connection or not self.cursor:
            return False, "Database connection failed"

        try:
            month_names = ["January", "February", "March", "April", "May", "June",
                           "July", "August", "September", "October", "November", "December"]
            month_name = month_names[month - 1]

            self.cursor.execute("""
                SELECT 
                    COUNT(*) as total_appointments,
                    SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END) as completed,
                    SUM(CASE WHEN status = 'failed' THEN 1 ELSE 0 END) as failed,
                    SUM(CASE WHEN status = 'noshow' THEN 1 ELSE 0 END) as no_show,
                    COUNT(DISTINCT owner_ID) as unique_owners,
                    COUNT(DISTINCT pet_ID) as unique_pets
                FROM appointmentform 
                WHERE MONTH(scheduled_Date) = %s 
                AND YEAR(scheduled_Date) = %s
                AND status != 'pending'
            """, (month, year))
            stats = self.cursor.fetchone() or {}

            total_appointments = stats.get('total_appointments', 0)
            if total_appointments == 0:
                return False, f"No appointment data found for {month_name} {year}.\n\nPlease select a different month or year with existing appointments."

            self.cursor.execute("""
                SELECT 
                    CONCAT_WS(' ', s.FName, s.LName) as clinician_name,
                    c.specialization,
                    COUNT(*) as appointment_count,
                    ROUND(AVG(CASE WHEN af.status = 'success' THEN 1 ELSE 0 END) * 100, 1) as success_rate
                FROM appointmentform af
                JOIN staff s ON af.clinician_ID = s.staff_ID
                JOIN clinician c ON s.staff_ID = c.clinician_ID
                WHERE MONTH(af.scheduled_Date) = %s 
                AND YEAR(af.scheduled_Date) = %s
                AND s.role = 'clinician'
                AND af.status != 'pending'
                GROUP BY af.clinician_ID, s.FName, s.LName, c.specialization
                ORDER BY appointment_count DESC
            """, (month, year))
            clinicians = self.cursor.fetchall()

            self.cursor.execute("""
                SELECT 
                    p.species,
                    COUNT(*) as count,
                    ROUND((COUNT(*) / (SELECT COUNT(*) FROM appointmentform 
                                     WHERE MONTH(scheduled_Date) = %s 
                                     AND YEAR(scheduled_Date) = %s
                                     AND status != 'pending')) * 100, 1) as percentage
                FROM appointmentform af
                JOIN pet p ON af.pet_ID = p.pet_ID
                WHERE MONTH(af.scheduled_Date) = %s 
                AND YEAR(af.scheduled_Date) = %s
                AND af.status != 'pending'
                GROUP BY p.species
                ORDER BY count DESC
            """, (month, year, month, year))
            species = self.cursor.fetchall()

            self.cursor.execute("""
                SELECT 
                    t.priority_level,
                    COUNT(*) as count,
                    ROUND((COUNT(*) / (SELECT COUNT(*) FROM appointmentform 
                                     WHERE MONTH(scheduled_Date) = %s 
                                     AND YEAR(scheduled_Date) = %s
                                     AND status != 'pending')) * 100, 1) as percentage
                FROM appointmentform af
                JOIN triage t ON af.triage_ID = t.triage_ID
                WHERE MONTH(af.scheduled_Date) = %s 
                AND YEAR(af.scheduled_Date) = %s
                AND af.status != 'pending'
                GROUP BY t.priority_level
                ORDER BY 
                    CASE t.priority_level
                        WHEN 'L1 - Critical' THEN 1
                        WHEN 'L2 - Urgent' THEN 2
                        WHEN 'L3 - Standard' THEN 3
                        ELSE 4
                    END
            """, (month, year, month, year))
            priorities = self.cursor.fetchall()

            self.cursor.execute("""
                SELECT 
                    DAYNAME(scheduled_Date) as day_name,
                    DAYOFWEEK(scheduled_Date) as day_num,
                    COUNT(*) as appointment_count
                FROM appointmentform 
                WHERE MONTH(scheduled_Date) = %s 
                AND YEAR(scheduled_Date) = %s
                AND status != 'pending'
                GROUP BY DAYOFWEEK(scheduled_Date), DAYNAME(scheduled_Date)
                ORDER BY day_num
            """, (month, year))
            days = self.cursor.fetchall()

            self.cursor.execute("""
                SELECT 
                    p.pet_name,
                    p.species,
                    CONCAT_WS(' ', o.FName, o.LName) as owner_name,
                    COUNT(*) as visit_count
                FROM appointmentform af
                JOIN pet p ON af.pet_ID = p.pet_ID
                JOIN owner o ON p.owner_ID = o.owner_ID
                WHERE MONTH(af.scheduled_Date) = %s 
                AND YEAR(af.scheduled_Date) = %s
                AND af.status != 'pending'
                GROUP BY af.pet_ID, p.pet_name, p.species, o.FName, o.LName
                HAVING COUNT(*) > 1
                ORDER BY visit_count DESC
                LIMIT 5
            """, (month, year))
            frequent_visitors = self.cursor.fetchall()

            report_data = {
                'month': month,
                'month_name': month_name,
                'year': year,
                'stats': stats,
                'clinicians': clinicians,
                'species': species,
                'priorities': priorities,
                'days': days,
                'frequent_visitors': frequent_visitors,
                'generated_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }

            return True, report_data

        except Exception as e:
            print(f"Error generating report: {e}")
            return False, f"Error generating report: {str(e)}"