print("Welcome To Newgate Hospital ")

import re
import datetime
datedone = datetime.date.today()
# import  tkinter as tk
# import sqlite3

registered_staffs = []
registered_patients = []
registered_users = []  # New list to store User objects
medical_records = []   # List to store medical records

def validate_medical_email(email):
    medical_mail_pattern  = r"^[A-Za-z0-9._%+-]+@(nwgmeds\.com)"
    return  re.match(medical_mail_pattern, email) is not None

def validate_non_medical_email(email):
    non_medical_pattern = r"^[A-Za-z0-9._%+-]+@(nwgnmeds\.com)"
    return re.match(non_medical_pattern, email) is not None

class User:
    def __init__(self, username, password, role, person=None):
        self.username = username
        self.password = password
        self.role = role
        self.person = person

    def verify_username_and_password(self, username, password):
        return self.username == username and self.password == password


class Person:
    def __init__(self, name, age, gender, contact_info):
        self.name = name
        self.age = age
        self.gender = gender
        self.contact_info = contact_info     #contains or describes how each person is to be reached

    def update_contact_info(self, contact_info):
        self.contact_info = contact_info

    def get_details(self):
        return self.name, self.age, self.gender, self.contact_info


class Staff(Person):
    def __init__(self, name, age, gender, contact_info, staff_id, salary, shift):
        Person.__init__(self, name, age, gender, contact_info)
        self.staff_id = staff_id
        self._salary = salary #protected  attribute
        self.shift = shift


    def get_salary(self):
        return self._salary

    def set_salary(self, salary):
        self._salary = salary

class NonMedicalStaff(Staff):
    DEFAULT_SALARY = 50000
    def __init__(self, name, age, gender, contact_info, staff_id,  shift):
        super().__init__(name, age, gender, contact_info, staff_id, NonMedicalStaff.DEFAULT_SALARY, shift)

class Driver(NonMedicalStaff):
    def __init__(self, name, age, gender, contact_info, staff_id,  shift, license_number):
        super().__init__(name, age, gender, contact_info, staff_id,  shift)
        self.license_number = license_number
        self._salary = 50000
class Receptionist(NonMedicalStaff):
    def __init__(self, name, age, gender, contact_info, staff_id, shift, desk_number): #can set different salaries per instance of this class
        super().__init__(name, age, gender, contact_info, staff_id, shift)
        self.desk_number = desk_number
        self._salary = 80000


class MedicalStaff(Staff):
    DEFAULT_SALARY = 200000
    def __init__(self, name, age, gender, contact_info, staff_id,  shift):
        super().__init__(name, age, gender, contact_info, staff_id, MedicalStaff.DEFAULT_SALARY, shift) #salary is static across all nurses
class Doctor(MedicalStaff):
    def __init__(self, name, age, gender, contact_info, staff_id, shift, office_number):
        super().__init__(name, age, gender, contact_info, staff_id, shift)
        self.office_number = office_number
        self._salary = 180000
class Nurse(MedicalStaff):
    def __init__(self, name, age, gender, contact_info, staff_id, shift, ward):
        super().__init__(name, age, gender, contact_info, staff_id,  shift)
        self.ward = ward
        self._salary = 85000
class LaboratoryAttendant(MedicalStaff):
    def __init__(self, name, age, gender, contact_info, staff_id, lab_section, shift):
        super().__init__(name, age, gender, contact_info, staff_id, shift)
        self.lab_section = lab_section
        self._salary = 80000

class Patient(Person):
    def __init__(self, name, age, gender, contact_info, patient_reg_num, patient_age, medical_info=None):
        super().__init__(name, age, gender, contact_info)
        self.patient_reg_num = patient_reg_num
        self.patient_age = patient_age
        self.medical_info = medical_info

    def validate_patient_reg_num(self, patient_reg_num):
        patient_reg_pattern = r"^NGMPAT\|\d{4}\|\d{2,}\|\d{2,}$"
        return re.match(patient_reg_pattern, patient_reg_num) is not None

class ContactInfo:
    def __init__(self, phone, email, address):
        self.phone = phone
        self.email = email
        self.address = address

    def update_contact(self, phone=None, email=None, address=None):
        self.phone = phone
        self.email = email
        self.address = address

    def get_contact_info(self):
        return {
            "Phone": {self.phone},
            "Email": {self.email},
            "Address": {self.address}
        }
    def print_contact_info(self):
        print("Your Contact Info As Follows: ")
        for key, value in self.get_contact_info().items():
            print(f" -{key}:{value}")


class Hospital:
    def __init__(self, name, address, contact_info, departments=None, staff=None):
        self.name = name
        self.address = address
        self.contact_info = contact_info
        self.departments = []
        self.staff = []
        self.patients = []

    def add_department(self, department):
        self.departments.append(department)
    def add_staff(self, staff):
        self.staff.append(staff)
    def register_patient(self, patient):
        self.patients.append(patient)
    def get_departments(self):
        return self.departments
    def get_patient_list(self):
        return self.patients
    def get_staff_list(self):
        return self.staff

class Department:
    def __init__(self, department_name, head_of_department, department_doctors, department_nurses):
        self.department_name = department_name
        self.head_of_department = head_of_department
        self.department_doctors = department_doctors
        self.department_nurses = department_nurses

    def assign_head(self, doctor):
        self.head_of_department = doctor
    def add_doctor(self, doctor):
        self.department_doctors.append(doctor)
    def add_nurse(self, nurse):
        self.department_nurses.append(nurse)
    def get_doctor(self):
        return self.department_doctors
    def get_nurse(self):
        return self.department_nurses

class Appointment:
    def __init__(self, appointment_id, patient, doctor, date_and_time, status):
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date_and_time = date_and_time
        self.status = status

    def _update_status(self, status):
        self.status = status
    def reschedule_appointment(self, new_date_and_time):
        self.date_and_time = new_date_and_time
class MedicalInfo:
    def __init__(self, blood_group, genotype):
        self._blood_group = blood_group
        self.__genotype = genotype #static not meant to change genotype do not change in real life
        self._allergies = []

    def get_blood_group(self): #getter methods
        return self._blood_group

    def get_genotype(self):    #getter methods
        return self.__genotype
    def get_medical_info(self): #returns
        return {
            "Blood Group" : self._blood_group,
            "Genotype" : self.__genotype,
            "Allergies"  : self._allergies if self._allergies else None
        }
    def print_medical_info(self): #prints to the screen
        for key, value in self.get_medical_info().items():
            print(f" -{key}:{value}")
    @classmethod
    def collect_medical_info(cls): #works by passing the medical_info class inside of this method, works with the @class method
        blood_group = input("Enter Blood Group(O+, O-, A+, A-): ")
        genotype = input("Enter Genotype(AA, AS, SS): ")

        allergies_input = input("Enter Your Allergies: ")
        allergies = [a.strip() for a in allergies_input.split(",") ] if allergies_input else None
class MedicalRecord:
    def __init__(self, record_id, patient, doctor, diagnosis, treatment, date):
        self.record_id = record_id
        self.patient = patient
        self.doctor = doctor
        self.diagnosis = diagnosis
        self.treatment = treatment
        self.date = date

    def _update_treatment(self, treatment, new_treatment):
        self.treatment = new_treatment
        self.treatment = treatment

    def get_medical_summary(self):
        return f"Diagnosis : {self.diagnosis}, Treatment : {self.treatment} "

class Billing:
    def __init__(self, billing_id, patient, items=None, total_amount=0, date=None):
        self.billing_id = billing_id
        self.patient = patient
        self.items = []
        self.total_amount = total_amount
        self.date = date

    def _add_item(self, item, description, cost):
        self.items.append((item, description, cost))

    def __calculate_total(self):
        return sum(cost for _, _, cost in self.items)

    def process_payment(self):
        self.total_amount = self.__calculate_total()
        return f"Processing Payment of {self.total_amount} for {self.patient}"

# Initialize hospital
hospital = Hospital("Newgate Hospital", "123 Hospital St", ContactInfo("123-456-7890", "info@newgate.com", "123 Hospital St"))



def sign_up():
    print("\n--- SIGN UP ---")
    user_type = input("Sign Up As:\n1. Patient\n2. Staff\nChoose Your Option (1/2): ").strip()

    if user_type == "1":
        print("\n--- PATIENT REGISTRATION ---")
        patient_name = input("Enter Patient Name: ").strip()
        patient_reg_num = input("Enter Patient Registration Number (Format: NGMPAT|YYYY|MM|DD): ").strip()

        # Validate patient registration number
        patient = Patient(None, None, None, None, patient_reg_num, None)
        if not patient.validate_patient_reg_num(patient_reg_num):
            print("Invalid Patient Registration Number Format!")
            return

        # Check if registration number already exists
        for existing_patient in registered_patients:
            if isinstance(existing_patient, Patient) and existing_patient.patient_reg_num == patient_reg_num:
                print("Patient Registration Number Already Exists!")
                return

        age = int(input("Enter Your Age: "))
        while True:
            gender = input("Enter Your Gender: ").strip()
            if gender in ["Male", "Female"]:
                break
            else:
                print("Invalid Gender, Gender must be Male or Female.!")
        phone = input("Phone: ").strip()
        email = input("Email: ").strip()
        address = input("Address: ").strip()

        contact_info = ContactInfo(phone, email, address)
        new_patient = Patient(patient_name, age, gender, contact_info, patient_reg_num, age)

        # Create user account
        username = input("Create Username: ").strip()
        password = input("Create Password: ").strip()

        # Check if username already exists
        for user in registered_users:
            if user.username == username:
                print("Username already exists!")
                return

        new_user = User(username, password, "patient", new_patient)
        registered_users.append(new_user)
        registered_patients.append(new_patient)
        hospital.register_patient(new_patient)

        print(f"Patient {patient_name} registered successfully! at {datedone}")
        print(f"Your Username Is : {username}")



    elif user_type == "2":
        print("\n--- STAFF REGISTRATION ---")
        # Ask if medical or nonmedical before collecting information
        staff_type = input("Enter Staff Type:\n1. Medical\n2. Non-Medical\nChoose (1/2): ").strip()
        if staff_type == "1":
            print("Medical Staff Registration")

        name = input("Enter Staff Name: ").strip()
        while True:
            try:
                staff_id = input("Enter Staff ID(NGH\\|MDS\\|\\d{3,}): ").strip()
                medical_staff_id_pattern = r"^NGH\|MDS\|\d{3,}$"
                if not re.match(medical_staff_id_pattern, staff_id):
                    print("Staff ID Does Not Match, expected id format : NGH|MDS|xxx")
                    continue
                break
            except Exception as e:
                print("Unexpected error:", e)

        while True:
            try:
                age = int(input("Enter Your Age: ").strip())
                if age <=  17:
                    print("Age Must Be 17 and Above")
                    continue
                break
            except ValueError:
                print("Age Provided Must Be In Integer")

        # Check if staff ID already exists
        for existing_staff in registered_staffs:
            if isinstance(existing_staff, Staff) and existing_staff.staff_id == staff_id:
                print("Staff ID Already Exists!")
                return

        while True:
            gender = input("Enter Your Gender: ").strip()
            if gender in ["Male", "Female"]:
                break
            else:
                print("Invalid Gender Must Be Male/Female")
        phone = input("Phone: ").strip()
        email = input("Email: ").strip()
        address = input("Address: ").strip()
        # salary = float(input("Enter Salary: "))
        shift = input("Enter Shift(Morning/Night): ").strip()

        contact_info = ContactInfo(phone, email, address)

        if staff_type == "1":
            staff_category = input("Enter Medical Staff Type:\n1. Nurse\n2. Laboratory Attendant\n3.Doctor\nChoose (1/2): ").strip()
            if staff_category == "1":
                ward = input("Enter Ward: ").strip()
                new_staff = Nurse(name, age, gender, contact_info, staff_id, shift, ward)
            elif staff_category == "2":
                lab_section = input("Enter Lab Section: ").strip()
                new_staff = LaboratoryAttendant(name, age, gender, contact_info, staff_id,  lab_section, shift)
            else:
                print("Invalid Choice!")
                return

        elif staff_type == "2":
            staff_category = input("Enter Non-Medical Staff Type:\n1. Driver\n2. Receptionist\nChoose (1/2): ").strip()
            if staff_category == "1":
                license_number = input("Enter License Number: ").strip()
                new_staff = Driver(name, age, gender, contact_info, staff_id,  shift, license_number)
            elif staff_category == "2":
                desk_number = input("Enter Desk Number: ").strip()
                new_staff = Receptionist(name, age, gender, contact_info, staff_id, shift, desk_number)
            elif  staff_category == "3":
                office_number = input("Enter Office Number: ").strip()
                new_staff = Doctor(name, age, gender, contact_info, staff_id, shift, office_number)
            else:
                print("Invalid Choice!")
                return
        else:
            print("Invalid Choice!")
            return

        # Create user account
        username = input("Create Username: ").strip()
        password = input("Create Password: ").strip()

        # Check if username already exists
        for user in registered_users:
            if user.username == username:
                print("Username already exists!")
                return

        new_user = User(username, password, "staff", new_staff)
        registered_users.append(new_user)
        registered_staffs.append(new_staff)
        hospital.add_staff(new_staff)

        print(f"Staff {name} registered successfully!")
        print(f"Your Salary Is : {new_staff.get_salary()}")
        print(f"Username: {username}") 
    else:
        print("Invalid Choice!")


def login():
    print("----- Login -----")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    for user in registered_users:
        if user.username == username and user.password == password:
            print(f"Welcome {user.username}!")

            if user.role == "staff":
                staff_obj = user.person  # The actual Staff object
                print(f"Staff with ID: {staff_obj.staff_id} logged in successfully")
            elif user.role == "patient":
                patient_obj = user.person
                print(f"Patient with Reg No: {patient_obj.patient_reg_num} logged in successfully at {datedone}")
                print("What Activity Do You Want To Carry Out? ")
                patient_activity_menu(patient_obj)
            return  # stop after successful login

    print("Invalid username or password. Try again.")

def patient_activity_menu(patient):
    """Display available activities for patients after login"""
    while True:
        print("\n--- PATIENT ACTIVITIES ---")
        print("1. Collect Medical Information")
        print("2. View Medical Information")
        print("3. Book an Appointment")
        print("4. View Medical Records")
        print("5. View Billing Information")
        print("6. View Contact Information")
        print("7. Update Contact Information")
        print("8. View Appointment History")
        print("9. Delete Patient Record")
        print("10. Delete Staff Record")
        print("11. Delete Medical Record")
        print("12. Delete Medical Information")
        print("13. Logout")
        
        choices = input("Select an activity (1-13): ").strip()
        
        if choices == "1":
            collect_medical_info(patient)
        elif choices == "2":
            view_medical_information(patient)
        elif choices == "3":
            book_appointment(patient)
        elif choices == "4":
            view_medical_records(patient)
        elif choices == "5":
            view_billing_info(patient)
        elif choices == "6":
            view_contact_info(patient)
        elif choices == "7":
            update_contact_info(patient)
        elif choices == "8":
            view_appointment_history(patient)
        elif choices == "9":
            delete_patient_record(patient)
        elif choices == "10":
            delete_staff_record(patient)
        elif choices == "11":
            delete_medical_record(patient)
        elif choices == "12":
            delete_medical_information(patient)
        elif choices == "13":
            print("Logging out...")
            break
        else:
            print("Invalid choice! Please select a valid option (1-8).")
def collect_medical_info(patient):
    print(f"collecting medical information for {patient.name}...")
    blood_group = input("Enter Blood Group: ").strip()
    genotype = input("Enter Genotype: ").strip()
    allergies_input = input("Enter allergy: ").strip()
    medical_info = MedicalInfo(blood_group, genotype)
    if allergies_input:
        medical_info._allergies = [a.strip() for a in allergies_input.split(",")]
    patient.medical_info = medical_info
    print("Medical information collected successfully!")
def view_medical_information(patient):
    print(f"Medical Information for {patient.name}:")
    if hasattr(patient, "medical_info"):
        patient.medical_info.print_medical_info()
    else:
        print(f"No Medical Information for {patient.name}!")



def book_appointment(patient):
    """Placeholder function for booking appointments"""
    print(f"\n--- BOOK APPOINTMENT FOR {patient.name} ---")
    print("This feature is under development.")
    print("Available doctors:")
    for staff in hospital.staff:
        if isinstance(staff, Doctor):
            print(f"- Dr. {staff.name} (Office: {staff.office_number})")
    
    input("Press Enter to continue...")

def view_medical_records(patient):
    """Placeholder function for viewing medical records"""
    print(f"\n--- MEDICAL RECORDS FOR {patient.name} ---")
    print("This feature is under development.")
    print(f"Patient: {patient.name}")
    print(f"Registration No: {patient.patient_reg_num}")
    print("No medical records found.")
    input("Press Enter to continue...")

def view_billing_info(patient):
    """Placeholder function for viewing billing information"""
    print(f"\n--- BILLING INFORMATION FOR {patient.name} ---")
    print("This feature is under development.")
    print(f"Patient: {patient.name}")
    print("No billing information found.")
    input("Press Enter to continue...")
def view_contact_info(patient):
    if hasattr(patient, "contact_info") and patient.contact_info:
        patient.contact_info.print_contact_info()
    else:
        print("No Contact Information Found !")
def update_contact_info(patient):
    """Function to update patient contact information"""
    print(f"\n--- UPDATE CONTACT INFORMATION FOR {patient.name} ---")
    print("Current contact information:")
    print(f"Phone: {patient.contact_info.phone}")
    print(f"Email: {patient.contact_info.email}")
    print(f"Address: {patient.contact_info.address}")
    
    new_phone = input("Enter new phone (or press Enter to keep current): ").strip()
    new_email = input("Enter new email (or press Enter to keep current): ").strip()
    new_address = input("Enter new address (or press Enter to keep current): ").strip()
    
    if new_phone:
        patient.contact_info.phone = new_phone
    if new_email:
        patient.contact_info.email = new_email
    if new_address:
        patient.contact_info.address = new_address
    
    print("Contact information updated successfully!")
    input("Press Enter to continue...")

def view_appointment_history(patient):
    """Placeholder function for viewing appointment history"""
    print(f"\n--- APPOINTMENT HISTORY FOR {patient.name} ---")
    print("This feature is under development.")
    print("No appointment history found.")
    input("Press Enter to continue...")
def delete_patient_record(patient):
    print(f"\n--- DELETE RECORD FOR {patient.name} ---")
    patient_reg_num = input("Enter Patient Registration Number: ").strip()
    password = input("Enter Password: ").strip()

    # Verify the password
    for user in registered_users:
        if user.role == "patient" and user.person.patient_reg_num == patient_reg_num:
            if user.password == password:
                # Find and delete the patient record
                for existing_patient in registered_patients:
                    if existing_patient.patient_reg_num == patient_reg_num:
                        registered_patients.remove(existing_patient)
                        print(f"Patient record for {existing_patient.name} deleted successfully.")
                        return
                print("Patient not found.")
                return
    print("Invalid registration number or password.")
def delete_staff_record(staff):
    print(f"\n--- DELETE STAFF FOR {staff.name} ---")
    staff_reg_num = input("Enter Staff Registration Number: ").strip()
    password = input("Enter Password: ").strip()

    # Verify the password
    for user in registered_users:
        if user.role == "staff" and user.person.staff_id == staff_reg_num:
            if user.password == password:
                # Find and delete the staff record
                for existing_staff in registered_staffs:
                    if existing_staff.staff_id == staff_reg_num:
                        registered_staffs.remove(existing_staff)
                        print(f"Staff record for {existing_staff.name} deleted successfully.")
                        return
                print("Staff not found.")
                return
    print("Invalid registration number or password.")
def add_medical_record(patient, doctor, diagnosis, treatment):
    record_id = f"MR-{len(medical_records) + 1}"  # Simple ID generation
    date = datetime.date.today()
    new_record = MedicalRecord(record_id, patient, doctor, diagnosis, treatment, date)
    medical_records.append(new_record)
    print(f"Medical record {record_id} added successfully.")

def delete_medical_record(patient):
    print(f"\n--- DELETE MEDICAL RECORD FOR {patient.name} ---")
    record_id = input("Enter Medical Record ID to delete: ").strip()
    password = input("Enter Your Password for verification: ").strip()

    # Verify the password
    for user in registered_users:
        if user.role == "patient" and user.person.patient_reg_num == patient.patient_reg_num:
            if user.password == password:
                # Find and delete the medical record
                for record in medical_records:
                    if record.record_id == record_id and record.patient.patient_reg_num == patient.patient_reg_num:
                        medical_records.remove(record)
                        print(f"Medical record {record_id} deleted successfully.")
                        return
                print("Medical record not found or you don't have permission to delete this record.")
                return
    print("Invalid password.")
    
def delete_medical_information(patient):
    print(f"\n--- DELETE MEDICAL INFORMATION FOR {patient.name} ---")
    password = input("Enter Your Password for verification: ").strip()

    # Verify the password
    for user in registered_users:
        if user.role == "patient" and user.person.patient_reg_num == patient.patient_reg_num:
            if user.password == password:
                # Delete the medical information
                patient.medical_info = None
                print("Medical information deleted successfully.")
                return
    print("Invalid password.")
while True:
    print("\n--- MAIN MENU ---")
    choice = input("Would you like to:\n1. Sign Up\n2. Login\n3. Exit\nChoose Option (1/2/3): ").strip()

    if choice == "1":
        sign_up()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid Choice! Please try again.")
