from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication
from Apruvet_Model.ReceptionistModel import ReceptionistModel


class ReceptionistController:
    def __init__(self, model=None, receptionist_id=None):
        self.model = model or ReceptionistModel()
        self.receptionist_id = receptionist_id
        self.model.connect()
        print(f"Welcome, Receptionist: {receptionist_id}")

    def get_receptionist_info(self):
        if not self.receptionist_id:
            return None

        return self.model.get_receptionist_info(self.receptionist_id)

    def get_pending_requests(self):
        return self.model.row_Display()

    def get_request_details(self, request_id):
        return self.model.view_row_Display(request_id)

    def get_all_owners(self):
        return self.model.ownerrow_Display()

    def get_owner_details(self, owner_id):
        return self.model.view_ownerrow_Display(owner_id)

    def add_owner(self, fname, mname, lname, phone):
        if not fname or not lname or not phone:
            return False, "Please fill in all required fields (First Name, Last Name, Phone)"

        success = self.model.insert_toOwner(fname.strip(), mname.strip() if mname else None, lname.strip(), phone.strip())
        if success:
            return True, "Owner added successfully!"
        return False, "Failed to add owner. Please check the phone number is unique."

    def add_pet(self, owner_id, pet_name, species, breed, date_of_birth, gender):
        if not owner_id:
            return False, "Owner is required."
        if not pet_name or not species:
            return False, "Please fill in Pet Name and Species."

        success = self.model.insert_toPet(owner_id, pet_name.strip(), species.strip(), breed.strip() if breed else None, date_of_birth, gender)
        return (True, "Pet added successfully!") if success else (False, "Failed to add pet.")

    def get_all_clinicians(self):
        return self.model.get_all_clinicians()

    def get_all_triage_levels(self):
        return self.model.get_all_triage_levels()

    def get_timeblocks(self):
        return self.model.get_timeblocks()

    def get_clinicians_by_timeblock(self, timeblock):
        return self.model.get_clinicians_by_timeblock(timeblock)

    def get_clinician_load(self, clinician_id, scheduled_date=None):
        return self.model.get_clinician_load(clinician_id, scheduled_date)

    def get_pet_options(self, owner_id):
        pets = self.model.get_owner_pets(owner_id)
        return [{'id': pet['id'], 'label': f"{pet['name']} ({pet['species']})"} for pet in pets]

    def get_clinicians_with_load(self, timeblock, scheduled_date, max_load=8):
        clinicians = self.get_clinicians_by_timeblock(timeblock)
        available_options = []
        fully_booked_options = []

        for clinician in clinicians:
            load_count = self.get_clinician_load(clinician['id'], scheduled_date)

            is_active = self.model.is_clinician_active(clinician['id'])

            if load_count >= max_load:
                status = "FULLY BOOKED"
                category = fully_booked_options
            elif load_count >= 5:
                status = "BUSY"
                category = available_options
            elif load_count >= 3:
                status = "MODERATE"
                category = available_options
            else:
                status = "AVAILABLE"
                category = available_options

            if not is_active:
                status = "INACTIVE"
                category = fully_booked_options

            display_text = f"{clinician['name']} - {clinician['specialization']} [{status}]"
            category.append({
                'id': clinician['id'],
                'display': display_text,
                'name': clinician['name'],
                'specialization': clinician['specialization'],
                'load': load_count,
                'status': status,
                'is_active': is_active,
                'is_available': is_active and load_count < max_load
            })

        available_options.sort(key=lambda x: x['load'])

        return available_options, fully_booked_options

    def get_clinician_loads_for_date(self, target_date):
        return self.model.get_clinician_loads_for_date(target_date)

    def get_daily_counts(self, target_date):
        return self.model.get_daily_counts(target_date)

    def get_owner_pets(self, owner_id):
        return self.model.get_owner_pets(owner_id)

    def create_appointment(self, receptionist_id, clinician_id, owner_id, pet_id, triage_id, concern, scheduled_date):
        if not owner_id:
            return False, "Please select an owner"
        if not pet_id:
            return False, "Please select a pet"
        if not clinician_id:
            return False, "Please select a clinician"
        if not triage_id:
            return False, "Please select a priority level"
        if not concern or not str(concern).strip():
            return False, "Please enter a concern description"

        if not self.is_clinician_active(clinician_id):
            return False, "This clinician account is deactivated. Please select another clinician."

        max_load = 8
        is_available, load_message = self.model.is_clinician_available(clinician_id, scheduled_date, max_load)
        if not is_available:
            return False, load_message

        if self.model.has_existing_appointment_for_pet(pet_id, scheduled_date):
            return False, f"This pet already has a pending or accepted appointment on {scheduled_date}. Please choose a different date or check existing appointments."

        success = self.model.create_appointment(
            receptionist_id,
            clinician_id,
            owner_id,
            pet_id,
            triage_id,
            concern,
            scheduled_date
        )
        return (True, "Appointment request submitted successfully!") if success else (False, "Failed to submit appointment request.")

    def update_appointment_status(self, appointment_id, status):
        return self.model.update_appointment_status(appointment_id, status)

    def auto_cleanup_past_due_requests(self):
        return self.model.auto_fail_past_due_requests()

    def refresh_pending_requests(self):
        return self.model.get_pending_requests_with_filter()

    def is_clinician_active(self, clinician_id):
        return self.model.is_clinician_active(clinician_id)

    def handle_logout(self, view):
        try:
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
