

import json
import os

# import all the classes and functions from other files
from admin import Admin, check_admin_login, update_admin_info
from admin import show_discharged_patients, print_doctors_to_file
from admin import print_patients_to_file, create_management_report
from doctor import Doctor, add_doctor, view_one_doctor, view_all_doctors
from doctor import update_doctor, delete_doctor, show_doctor_patients
from patient import Patient, view_one_patient, view_all_patients
from patient import add_patient, assign_doctor_to_patient, move_patient_to_another_doctor
from patient import discharge_patient, view_family_patients, view_all_families
from patient import show_my_doctor


# global variables to store all our data
admins = {}
doctors = {}
patients = {}
discharged_patients = {}
data_file = 'hospital_data.json'


# function to save everything to the file
def save_all_data():
    # create a big dictionary with all our data
    data = {
        'admins': {},
        'doctors': {},
        'patients': {},
        'discharged_patients': {}
    }
    
    # convert all admins to dictionaries
    for username in admins:
        data['admins'][username] = admins[username].to_dict()
    
    # convert all doctors to dictionaries
    for doc_id in doctors:
        data['doctors'][doc_id] = doctors[doc_id].to_dict()
    
    # convert all patients to dictionaries
    for pat_id in patients:
        data['patients'][pat_id] = patients[pat_id].to_dict()
    
    # convert all discharged patients to dictionaries
    for pat_id in discharged_patients:
        data['discharged_patients'][pat_id] = discharged_patients[pat_id].to_dict()
    
    # now save to file
    f = open(data_file, 'w')
    json.dump(data, f, indent=4)
    f.close()
    print("\nData has been saved!")


# function to load all data from the file
def load_all_data():
    global admins, doctors, patients, discharged_patients
    
    # first check if the file even exists
    if not os.path.exists(data_file):
        print("\nNo previous data found. Starting fresh.")
        return
    
    try:
        # open and read the file
        f = open(data_file, 'r')
        data = json.load(f)
        f.close()
        
        # load all admins
        for username in data.get('admins', {}):
            admin_data = data['admins'][username]
            admins[username] = Admin(
                admin_data['username'],
                admin_data['password'],
                admin_data['name'],
                admin_data['address']
            )
        
        # load all doctors
        for doc_id in data.get('doctors', {}):
            doctor_data = data['doctors'][doc_id]
            doc = Doctor(
                doctor_data['doctor_id'],
                doctor_data['name'],
                doctor_data['address'],
                doctor_data['mobile'],
                doctor_data['specialization']
            )
            doc.patients = doctor_data.get('patients', [])
            doctors[doc_id] = doc
        
        # load all patients
        for pat_id in data.get('patients', {}):
            patient_data = data['patients'][pat_id]
            p = Patient(
                patient_data['patient_id'],
                patient_data['name'],
                patient_data['surname'],
                patient_data['address'],
                patient_data['mobile'],
                patient_data['age'],
                patient_data['symptoms'],
                patient_data['illness_type']
            )
            p.assigned_doctor_id = patient_data.get('assigned_doctor_id')
            p.appointments = patient_data.get('appointments', [])
            patients[pat_id] = p
        
        # load all discharged patients
        for pat_id in data.get('discharged_patients', {}):
            patient_data = data['discharged_patients'][pat_id]
            p = Patient(
                patient_data['patient_id'],
                patient_data['name'],
                patient_data['surname'],
                patient_data['address'],
                patient_data['mobile'],
                patient_data['age'],
                patient_data['symptoms'],
                patient_data['illness_type']
            )
            p.assigned_doctor_id = patient_data.get('assigned_doctor_id')
            p.appointments = patient_data.get('appointments', [])
            discharged_patients[pat_id] = p
        
        print("\nData loaded successfully!")
    
    except Exception as error:
        print(f"\nError loading data: {error}")


# function to add some sample data for testing
def add_sample_data():
    print("\n--- ADDING SAMPLE DATA ---")
    
    # add some doctors
    add_doctor(doctors, "D001", "Dr. John Smith", "123 Medical St", "1234567890", "Cardiology")
    add_doctor(doctors, "D002", "Dr. Sarah Johnson", "456 Health Ave", "2345678901", "Pediatrics")
    add_doctor(doctors, "D003", "Dr. Michael Brown", "789 Care Rd", "3456789012", "Orthopedics")
    
    # add some patients
    p1 = Patient("P001", "Alice", "Williams", "10 Oak St", "4567890123", 35, "Chest pain", "Heart Disease")
    patients["P001"] = p1
    
    p2 = Patient("P002", "Bob", "Williams", "10 Oak St", "5678901234", 8, "Fever", "Flu")
    patients["P002"] = p2
    
    p3 = Patient("P003", "Charlie", "Smith", "20 Elm St", "6789012345", 45, "Back pain", "Spinal Issues")
    patients["P003"] = p3
    
    p4 = Patient("P004", "Diana", "Smith", "20 Elm St", "7890123456", 42, "Joint pain", "Arthritis")
    patients["P004"] = p4
    
    p5 = Patient("P005", "Eve", "Johnson", "30 Pine St", "8901234567", 28, "High BP", "Hypertension")
    patients["P005"] = p5
    
    # assign doctors to patients
    assign_doctor_to_patient(patients, doctors, "P001", "D001")
    assign_doctor_to_patient(patients, doctors, "P002", "D002")
    assign_doctor_to_patient(patients, doctors, "P003", "D003")
    assign_doctor_to_patient(patients, doctors, "P004", "D003")
    assign_doctor_to_patient(patients, doctors, "P005", "D001")
    
    # add some appointments
    p1.appointments.append("2024-01-15")
    p1.appointments.append("2024-02-20")
    p2.appointments.append("2024-01-20")
    p3.appointments.append("2024-01-25")
    p3.appointments.append("2024-02-15")
    p4.appointments.append("2024-02-10")
    p5.appointments.append("2024-01-30")
    
    save_all_data()
    print("\nSample data has been added successfully!")


# Admin menu - shows all admin options
def admin_menu(admin):
    while True:
        # print the menu
        print("\n" + "="*60)
        print(f"ADMIN MENU - Welcome, {admin.name}!")
        print("="*60)
        print("1.  Register Doctor")
        print("2.  View All Doctors")
        print("3.  Update Doctor")
        print("4.  Delete Doctor")
        print("5.  View All Patients")
        print("6.  Register Patient")
        print("7.  Assign Doctor to Patient")
        print("8.  Relocate Patient")
        print("9.  Discharge Patient")
        print("10. View Discharged Patients")
        print("11. View All Families")
        print("12. Update My Information")
        print("13. Generate Management Report")
        print("14. Add Sample Data (For Testing)")
        print("15. Logout")
        print("="*60)
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # register a new doctor
            print("\n--- REGISTER DOCTOR ---")
            doc_id = input("Enter Doctor ID: ")
            name = input("Enter Doctor Name: ")
            address = input("Enter Address: ")
            mobile = input("Enter Mobile: ")
            spec = input("Enter Specialization: ")
            add_doctor(doctors, doc_id, name, address, mobile, spec)
            save_all_data()
        
        elif choice == '2':
            # view all doctors
            view_all_doctors(doctors)
        
        elif choice == '3':
            # update doctor
            print("\n--- UPDATE DOCTOR ---")
            doc_id = input("Enter Doctor ID: ")
            if update_doctor(doctors, doc_id):
                save_all_data()
        
        elif choice == '4':
            # delete doctor
            print("\n--- DELETE DOCTOR ---")
            doc_id = input("Enter Doctor ID: ")
            confirm = input(f"Are you sure you want to delete doctor {doc_id}? (yes/no): ")
            if confirm.lower() == 'yes':
                if delete_doctor(doctors, patients, doc_id):
                    save_all_data()
        
        elif choice == '5':
            # view all patients
            view_all_patients(patients)
        
        elif choice == '6':
            # register a new patient
            print("\n--- REGISTER PATIENT ---")
            pat_id = input("Enter Patient ID: ")
            name = input("Enter Patient Name: ")
            surname = input("Enter Surname: ")
            address = input("Enter Address: ")
            mobile = input("Enter Mobile: ")
            age = input("Enter Age: ")
            symptoms = input("Enter Symptoms: ")
            illness = input("Enter Illness Type: ")
            # convert age to integer
            try:
                age = int(age)
                if add_patient(patients, pat_id, name, surname, address, mobile, age, symptoms, illness):
                    save_all_data()
            except:
                print("\nError: Age must be a number!")
        
        elif choice == '7':
            # assign doctor to patient
            print("\n--- ASSIGN DOCTOR TO PATIENT ---")
            pat_id = input("Enter Patient ID: ")
            doc_id = input("Enter Doctor ID: ")
            if assign_doctor_to_patient(patients, doctors, pat_id, doc_id):
                save_all_data()
        
        elif choice == '8':
            # relocate patient to another doctor
            print("\n--- RELOCATE PATIENT ---")
            pat_id = input("Enter Patient ID: ")
            new_doc_id = input("Enter New Doctor ID: ")
            if move_patient_to_another_doctor(patients, doctors, pat_id, new_doc_id):
                save_all_data()
        
        elif choice == '9':
            # discharge patient
            print("\n--- DISCHARGE PATIENT ---")
            pat_id = input("Enter Patient ID: ")
            confirm = input(f"Are you sure you want to discharge patient {pat_id}? (yes/no): ")
            if confirm.lower() == 'yes':
                if discharge_patient(patients, discharged_patients, doctors, pat_id):
                    save_all_data()
        
        elif choice == '10':
            # view discharged patients
            show_discharged_patients(discharged_patients)
        
        elif choice == '11':
            # view all families
            view_all_families(patients)
        
        elif choice == '12':
            # update admin info
            update_admin_info(admin)
            save_all_data()
        
        elif choice == '13':
            # generate management report
            create_management_report(doctors, patients)
        
        elif choice == '14':
            # add sample data
            add_sample_data()
        
        elif choice == '15':
            # logout
            print("\nLogged out successfully!")
            break
        
        else:
            print("\nInvalid choice! Please try again.")


# Doctor menu
def doctor_menu():
    print("\n--- DOCTOR LOGIN ---")
    doc_id = input("Enter Doctor ID: ")
    
    # check if doctor exists
    if doc_id not in doctors:
        print("\nError: Doctor not found!")
        return
    
    doc = doctors[doc_id]
    
    while True:
        print("\n" + "="*60)
        print(f"DOCTOR MENU - Welcome, Dr. {doc.name}!")
        print("="*60)
        print("1. View My Patient Details")
        print("2. View Specific Patient")
        print("3. Logout")
        print("="*60)
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # view all my patients
            show_doctor_patients(doctors, patients, doc_id)
        
        elif choice == '2':
            # view a specific patient
            print("\n--- VIEW SPECIFIC PATIENT ---")
            pat_id = input("Enter Patient ID: ")
            
            # check if patient exists and is assigned to this doctor
            if pat_id in patients:
                p = patients[pat_id]
                if p.assigned_doctor_id == doc_id:
                    view_one_patient(patients, doctors, pat_id)
                else:
                    print("\nError: This patient is not assigned to you!")
            else:
                print("\nError: Patient not found!")
        
        elif choice == '3':
            # logout
            print("\nLogged out successfully!")
            break
        
        else:
            print("\nInvalid choice! Please try again.")


# Patient menu
def patient_menu():
    print("\n--- PATIENT LOGIN ---")
    pat_id = input("Enter Patient ID: ")
    
    # check if patient exists
    if pat_id not in patients:
        print("\nError: Patient not found!")
        return
    
    p = patients[pat_id]
    
    while True:
        print("\n" + "="*60)
        print(f"PATIENT MENU - Welcome, {p.name}!")
        print("="*60)
        print("1. View My Assigned Doctor")
        print("2. View My Details")
        print("3. Logout")
        print("="*60)
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # view my assigned doctor
            show_my_doctor(patients, doctors, pat_id)
        
        elif choice == '2':
            # view my details
            view_one_patient(patients, doctors, pat_id)
        
        elif choice == '3':
            # logout
            print("\nLogged out successfully!")
            break
        
        else:
            print("\nInvalid choice! Please try again.")


# Main function - this is where the program starts
def main():
    global admins
    
    # load data from file
    load_all_data()
    
    # create default admin if there are no admins
    if len(admins) == 0:
        default_admin = Admin('admin', 'admin123', 'System Admin', '123 Hospital St')
        admins['admin'] = default_admin
        save_all_data()
    
    # print welcome message
    print("\n" + "="*60)
    print("HOSPITAL MANAGEMENT SYSTEM")
    print("Level 4 University Assignment")
    print("="*60)
    
    # main program loop
    while True:
        # show main menu
        print("\n" + "="*60)
        print("MAIN MENU")
        print("="*60)
        print("1. Admin Login")
        print("2. Doctor Login")
        print("3. Patient Login")
        print("4. Exit")
        print("="*60)
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # admin login
            print("\n--- ADMIN LOGIN ---")
            username = input("Enter Username: ")
            password = input("Enter Password: ")
            
            admin = check_admin_login(admins, username, password)
            if admin != None:
                print(f"\nLogin successful! Welcome, {admin.name}!")
                admin_menu(admin)
            else:
                print("\nError: Invalid username or password!")
        
        elif choice == '2':
            # doctor login
            doctor_menu()
        
        elif choice == '3':
            # patient login
            patient_menu()
        
        elif choice == '4':
            # exit program
            print("\nThank you for using Hospital Management System!")
            print("Goodbye!")
            break
        
        else:
            print("\nInvalid choice! Please try again.")


# this is what makes the program run
if __name__ == "__main__":
    main()