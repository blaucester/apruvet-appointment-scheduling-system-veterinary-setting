from mysql.connector.types import RowItemType, RowType
import mysql.connector
from datetime import datetime

class ReceptionistModel:
    def __init__(self):
        self.connection = None
        self.cursor = None

    def ensure_connection(self):
        try:
            if self.connection and self.connection.is_connected():
                return True

            if self.cursor:
                self.cursor.close()
            if self.connection:
                self.connection.close()

            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='apruvetdb',
                autocommit=True
            )
            self.cursor = self.connection.cursor()
            print("Connected to database")
            return True

        except mysql.connector.Error as e:
            print(f"Connection error: {e}")
            self.connection = None
            self.cursor = None
            return False

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='apruvetdb'
            )
            self.cursor = self.connection.cursor()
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

    def row_Display(self):
        if not self.ensure_connection():
            return []

        query = """
        SELECT af.appointmentform_ID, af.creation_Date, af.scheduled_Date, 
               CONCAT_WS(' ', owner.FName, owner.MName, owner.LName) AS owner_name, 
               af.status
        FROM appointmentform af
        JOIN owner ON af.owner_ID = owner.owner_ID
        WHERE af.status IN ('pending', 'accepted', 'rejected')
        ORDER BY af.scheduled_Date DESC
        """

        try:
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            requests = []
            for row in results:
                requests.append({
                    'id': row[0],
                    'creation_Date': str(row[1]) if row[1] else 'N/A',
                    'scheduled_Date': str(row[2]) if row[2] else 'N/A',
                    'owner_name': row[3] if row[3] else 'N/A',
                    'status': row[4],
                })
            return requests

        except mysql.connector.Error as e:
            print(f"Error fetching requests: {e}")
            return []

    def view_row_Display(self, request_id):
        if not self.ensure_connection():
            return None

        query = """
        SELECT 
            af.appointmentform_ID, af.creation_Date, af.scheduled_Date, af.status, af.concern, af.postnote,
            CONCAT_WS(' ', owner.FName, owner.MName, owner.LName) AS owner_name, owner.phone_number AS owner_phone,
            pet.pet_name, pet.species, pet.breed, pet.gender,
            CONCAT_WS(' ', receptionist.FName, receptionist.LName) AS receptionist_name,
            CONCAT_WS(' ', clinician_staff.FName, clinician_staff.LName) AS clinician_name,
            clinician.specialization, clinician.consultation_fee,
            triage.priority_level,
            triage.description AS triage_description
        FROM appointmentform af
        JOIN owner ON af.owner_ID = owner.owner_ID
        JOIN pet ON af.pet_ID = pet.pet_ID
        JOIN staff AS receptionist ON af.receptionist_ID = receptionist.staff_ID
        JOIN staff AS clinician_staff ON af.clinician_ID = clinician_staff.staff_ID
        JOIN clinician ON af.clinician_ID = clinician.clinician_ID
        JOIN triage ON af.triage_ID = triage.triage_ID
        WHERE af.appointmentform_ID = %s
        """

        try:
            self.cursor.execute(query, (request_id,))
            result = self.cursor.fetchone()

            if result:
                return {
                    'id': result[0],
                    'creation_Date': result[1],
                    'scheduled_Date': result[2],
                    'status': result[3],
                    'concern': result[4],
                    'postnote': result[5],
                    'owner_name': result[6],
                    'owner_phone': result[7],
                    'pet_name': result[8],
                    'pet_species': result[9],
                    'pet_breed': result[10],
                    'pet_gender': result[11],
                    'receptionist_name': result[12],
                    'clinician_name': result[13],
                    'clinician_specialization': result[14],
                    'consultation_fee': result[15],
                    'triage_priority': result[16],
                    'triage_description': result[17]
                }
            else:
                return None

        except mysql.connector.Error as e:
            print(f"Error fetching request details: {e}")
            return None

    def ownerrow_Display(self):
        if not self.ensure_connection():
            return []

        query = """
        SELECT owner_ID, FName, MName, LName, phone_number
        FROM owner
        ORDER BY owner_ID DESC
        """

        try:
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            owners = []
            for row in results:
                owners.append({
                    'id': row[0],
                    'fname': row[1],
                    'mname': row[2] if row[2] else '',
                    'lname': row[3],
                    'phone': row[4],
                    'full_name': f"{row[1]} {row[2] if row[2] else ''} {row[3]}".strip()
                })
            return owners

        except mysql.connector.Error as e:
            print(f"Error fetching owners: {e}")
            return []

    def view_ownerrow_Display(self, owner_id):
        if not self.ensure_connection():
            return None

        owner_query = """
        SELECT owner_ID, FName, MName, LName, phone_number
        FROM owner
        WHERE owner_ID = %s
        """

        pets_query = """
        SELECT pet_ID, pet_name, species, breed, date_of_birth, gender
        FROM pet
        WHERE owner_ID = %s
        ORDER BY pet_name
        """

        try:
            self.cursor.execute(owner_query, (owner_id,))
            owner_result = self.cursor.fetchone()

            if not owner_result:
                return None

            self.cursor.execute(pets_query, (owner_id,))
            pets_results = self.cursor.fetchall()

            pets = []
            for row in pets_results:
                pets.append({
                    'id': row[0],
                    'pet_name': row[1],
                    'species': row[2],
                    'breed': row[3] if row[3] else 'N/A',
                    'date_of_birth': str(row[4]) if row[4] else 'N/A',
                    'gender': row[5]
                })

            return {
                'id': owner_result[0],
                'fname': owner_result[1],
                'mname': owner_result[2] if owner_result[2] else '',
                'lname': owner_result[3],
                'phone': owner_result[4],
                'full_name': f"{owner_result[1]} {owner_result[2] if owner_result[2] else ''} {owner_result[3]}".strip(),
                'pets': pets
            }

        except mysql.connector.Error as e:
            print(f"Error fetching owner details: {e}")
            return None

    def insert_toOwner(self, fname, mname, lname, phone):
        if not self.ensure_connection():
            return False

        query = """
        INSERT INTO owner (FName, MName, LName, phone_number)
        VALUES (%s, %s, %s, %s)
        """

        try:
            self.cursor.execute(query, (fname, mname if mname else None, lname, phone))
            self.connection.commit()
            return True

        except mysql.connector.Error as e:
            print(f"Error inserting owner: {e}")
            self.connection.rollback()
            return False

    def insert_toPet(self, owner_id, pet_name, species, breed, date_of_birth, gender):
        if not self.ensure_connection():
            return False

        query = """
        INSERT INTO pet (owner_ID, pet_name, species, breed, date_of_birth, gender)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        try:
            self.cursor.execute(query, (
                owner_id,
                pet_name,
                species,
                breed if breed else None,
                date_of_birth if date_of_birth else None,
                gender
            ))
            self.connection.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error inserting pet: {e}")
            self.connection.rollback()
            return False

    def get_all_clinicians(self):
        if not self.ensure_connection():
            return []

        query = """
        SELECT c.clinician_ID, CONCAT_WS(' ', s.FName, s.LName) AS clinician_name, 
               c.specialization, c.consultation_fee, s.is_active
        FROM clinician c
        JOIN staff s ON c.clinician_ID = s.staff_ID
        ORDER BY s.LName, s.FName
        """

        try:
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            clinicians = []
            for row in results:
                clinicians.append({
                    'id': row[0],
                    'name': row[1],
                    'specialization': row[2],
                    'fee': row[3],
                    'is_active': bool(row[4])
                })
            return clinicians

        except mysql.connector.Error as e:
            print(f"Error fetching clinicians: {e}")
            return []

    def get_all_triage_levels(self):
        if not self.ensure_connection():
            return []

        query = """
        SELECT triage_ID, priority_level, description
        FROM triage
        ORDER BY triage_ID
        """

        try:
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            triage_levels = []
            for row in results:
                triage_levels.append({
                    'id': row[0],
                    'priority': row[1],
                    'description': row[2] if row[2] else ''
                })
            return triage_levels

        except mysql.connector.Error as e:
            print(f"Error fetching triage levels: {e}")
            return []

    def get_owner_pets(self, owner_id):
        if not self.ensure_connection():
            return []

        query = """
        SELECT pet_ID, pet_name, species, breed
        FROM pet
        WHERE owner_ID = %s
        ORDER BY pet_name
        """

        try:
            self.cursor.execute(query, (owner_id,))
            results = self.cursor.fetchall()

            pets = []
            for row in results:
                pets.append({
                    'id': row[0],
                    'name': row[1],
                    'species': row[2],
                    'breed': row[3] if row[3] else 'N/A'
                })
            return pets

        except mysql.connector.Error as e:
            print(f"Error fetching pets: {e}")
            return []

    def has_existing_appointment_for_pet(self, pet_id, scheduled_date):
        if not self.ensure_connection():
            return False

        query = """
        SELECT COUNT(*) 
        FROM appointmentform 
        WHERE pet_ID = %s 
        AND scheduled_Date = %s 
        AND status IN ('pending', 'accepted')
        """

        try:
            self.cursor.execute(query, (pet_id, scheduled_date))
            result = self.cursor.fetchone()
            return result[0] > 0 if result else False
        except mysql.connector.Error as e:
            print(f"Error checking existing appointment: {e}")
            return False

    def create_appointment(self, receptionist_id, clinician_id, owner_id, pet_id, triage_id, concern, scheduled_date):
        if not self.ensure_connection():
            return False

        query = """
        INSERT INTO appointmentform (receptionist_ID, clinician_ID, owner_ID, pet_ID, triage_ID, 
                                    concern, status, creation_Date, scheduled_Date)
        VALUES (%s, %s, %s, %s, %s, %s, 'pending', CURDATE(), %s)
        """

        processed_concern = concern.strip() if concern and concern.strip() else ""

        try:
            self.cursor.execute(query, (
                receptionist_id,
                clinician_id,
                owner_id,
                pet_id,
                triage_id,
                processed_concern,
                scheduled_date
            ))
            self.connection.commit()
            return True

        except mysql.connector.Error as e:
            print(f"Error creating appointment: {e}")
            self.connection.rollback()
            return False

    def get_timeblocks(self):
        timeblocks = [
            {'id': 1, 'time_block': 'morning', 'display_name': 'Morning'},
            {'id': 2, 'time_block': 'afternoon', 'display_name': 'Afternoon'},
            {'id': 3, 'time_block': 'evening', 'display_name': 'Evening'}
        ]
        return timeblocks

    def get_clinicians_by_timeblock(self, timeblock):
        if not self.ensure_connection():
            print(f"DEBUG: No database connection for timeblock: {timeblock}")
            return []

        try:

            timeblock_with_quotes = f"'{timeblock}'"

            query = """
            SELECT c.clinician_ID, CONCAT_WS(' ', s.FName, s.LName) AS clinician_name, 
                   c.specialization, c.consultation_fee, CAST(c.time_block AS CHAR) AS time_block,
                   s.is_active
            FROM clinician c
            JOIN staff s ON c.clinician_ID = s.staff_ID
            WHERE c.time_block = %s
            ORDER BY s.LName, s.FName
            """

            print(f"DEBUG: Executing query with parameter: {timeblock_with_quotes}")
            self.cursor.execute(query, (timeblock_with_quotes,))
            results = self.cursor.fetchall()

            clinicians = []
            for row in results:
                time_block_value = str(row[4]).strip() if row[4] else ''
                is_active = row[5] if len(row) > 5 else True

                clinicians.append({
                    'id': row[0],
                    'name': row[1],
                    'specialization': row[2],
                    'fee': row[3],
                    'time_block': time_block_value,
                    'is_active': bool(is_active)
                })

            return clinicians

        except mysql.connector.Error as e:
            print(f"Database error in get_clinicians_by_timeblock: {e}")
            import traceback
            traceback.print_exc()
            return []
        except Exception as e:
            print(f"General error in get_clinicians_by_timeblock: {e}")
            import traceback
            traceback.print_exc()
            return []

    def get_clinician_load(self, clinician_id, scheduled_date=None):
        if not self.ensure_connection():
            print(f"DEBUG: No connection for clinician load: {clinician_id}")
            return 0

        try:
            if scheduled_date:
                query = """
                SELECT COUNT(*) as appointment_count
                FROM appointmentform
                WHERE clinician_ID = %s 
                AND scheduled_Date = %s
                AND status IN ('pending', 'accepted')
                """
                self.cursor.execute(query, (clinician_id, scheduled_date))
            else:
                query = """
                SELECT COUNT(*) as appointment_count
                FROM appointmentform
                WHERE clinician_ID = %s
                AND status IN ('pending', 'accepted')
                AND scheduled_Date >= CURDATE()
                """
                self.cursor.execute(query, (clinician_id,))

            result = self.cursor.fetchone()
            count = result[0] if result else 0
            return count

        except mysql.connector.Error as e:
            print(f"Error getting clinician load: {e}")
            return 0

    def get_clinician_loads_for_date(self, target_date):
        if not self.ensure_connection():
            return []

        query = """
        SELECT c.clinician_ID,
               CONCAT_WS(' ', s.FName, s.LName) AS clinician_name,
               c.specialization,
               COUNT(af.appointmentform_ID) AS appt_count,
               s.is_active
        FROM clinician c
        JOIN staff s ON c.clinician_ID = s.staff_ID
        LEFT JOIN appointmentform af
            ON af.clinician_ID = c.clinician_ID
            AND af.scheduled_Date = %s
            AND af.status IN ('pending', 'accepted')
        GROUP BY c.clinician_ID, clinician_name, c.specialization, s.is_active
        ORDER BY clinician_name
        """

        try:
            self.cursor.execute(query, (target_date,))
            results = self.cursor.fetchall()
            loads = []
            for row in results:
                loads.append({
                    'id': row[0],
                    'name': row[1],
                    'specialization': row[2],
                    'count': row[3] or 0,
                    'is_active': bool(row[4])
                })
            return loads
        except mysql.connector.Error as e:
            print(f"Error fetching clinician loads: {e}")
            return []

    def get_daily_counts(self, target_date):
        if not self.ensure_connection():
            return {'pending': 0, 'appointments': 0}

        counts = {'pending': 0, 'appointments': 0}
        try:
            self.cursor.execute("""
                SELECT COUNT(*) FROM appointmentform
                WHERE status = 'pending'
            """)
            counts['pending'] = self.cursor.fetchone()[0]

            self.cursor.execute("""
                SELECT COUNT(*) FROM appointmentform
                WHERE scheduled_Date = %s
                AND status IN ('pending', 'accepted', 'completed')
            """, (target_date,))
            counts['appointments'] = self.cursor.fetchone()[0]
        except mysql.connector.Error as e:
            print(f"Error fetching daily counts: {e}")

        return counts

    def update_appointment_status(self, appointment_id, status):
        if not self.ensure_connection():
            return False

        query = "UPDATE appointmentform SET status = %s WHERE appointmentform_ID = %s"

        try:
            self.cursor.execute(query, (status.lower(), appointment_id))
            self.connection.commit()
            return True
        except mysql.connector.Error as e:
            print(f"Error updating appointment status: {e}")
            self.connection.rollback()
            return False

    def get_past_due_pending_requests(self):
        if not self.ensure_connection():
            return []

        query = """
        SELECT appointmentform_ID 
        FROM appointmentform 
        WHERE status = 'pending' 
        AND scheduled_Date < CURDATE()
        """

        try:
            self.cursor.execute(query)
            results = self.cursor.fetchall()
            return [row[0] for row in results]
        except mysql.connector.Error as e:
            print(f"Error fetching past due requests: {e}")
            return []

    def auto_fail_past_due_requests(self):
        if not self.ensure_connection():
            return 0

        past_due_ids = self.get_past_due_pending_requests()
        updated_count = 0

        for appt_id in past_due_ids:
            if self.update_appointment_status(appt_id, 'noshow'):
                updated_count += 1

        return updated_count

    def get_pending_requests_with_filter(self):
        self.auto_fail_past_due_requests()

        return self.row_Display()

    def get_receptionist_info(self, receptionist_id):
        if not self.ensure_connection():
            return None

        query = """
        SELECT CONCAT_WS(' ', FName, LName) as receptionist_name
        FROM staff 
        WHERE staff_ID = %s
        """

        try:
            self.cursor.execute(query, (receptionist_id,))
            result = self.cursor.fetchone()
            return result[0] if result else None
        except mysql.connector.Error as e:
            print(e)
            return None

    def is_clinician_available(self, clinician_id, scheduled_date, max_load=8):
        if not self.ensure_connection():
            return False, "Database connection error"

        query = """
        SELECT COUNT(*) as current_load
        FROM appointmentform 
        WHERE clinician_ID = %s 
        AND scheduled_Date = %s 
        AND status IN ('pending', 'accepted')
        """

        try:
            self.cursor.execute(query, (clinician_id, scheduled_date))
            result = self.cursor.fetchone()
            current_load = result[0] if result else 0

            if current_load >= max_load:
                return False, f"Clinician has reached maximum load ({max_load} appointments)"
            return True, f"Available ({current_load}/{max_load} slots used)"

        except mysql.connector.Error as e:
            print(e)
            return False, "Error checking availability"

    def is_clinician_active(self, clinician_id):
        if not self.ensure_connection():
            return False

        try:
            query = """
            SELECT is_active 
            FROM staff 
            WHERE staff_ID = %s
            """

            self.cursor.execute(query, (clinician_id,))
            result = self.cursor.fetchone()

            return result and result[0] == 1

        except mysql.connector.Error as e:
            print(e)
            return False

    def get_receptionists(self):
        if not self.ensure_connection():
            return []

        query = """
        SELECT staff_ID, CONCAT_WS(' ', FName, LName) as name
        FROM staff 
        WHERE role = 'receptionist' 
        AND is_active = 1
        ORDER BY LName, FName
        """

        try:
            self.cursor.execute(query)
            results = self.cursor.fetchall()

            receptionists = []
            for row in results:
                receptionists.append({
                    'id': row[0],
                    'name': row[1]
                })
            return receptionists
        except mysql.connector.Error as e:
            print(e)
            return []