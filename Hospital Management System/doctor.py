"""
Doctor Module - SIMPLIFIED VERSION
Contains Doctor class and functions
"""

# Simple Doctor class
class Doctor:
    def __init__(self, doctor_id, name, address, mobile, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.address = address
        self.mobile = mobile
        self.specialization = specialization
        self.patients = []  # List of patient IDs
    
    def to_dict(self):
        """Convert doctor to dictionary for saving"""
        return {
            'doctor_id': self.doctor_id,
            'name': self.name,
            'address': self.address,
            'mobile': self.mobile,
            'specialization': self.specialization,
            'patients': self.patients
        }


# Function to add a new doctor
def add_doctor(doctors, doctor_id, name, address, mobile, specialization):
    """Register a new doctor in the system"""
    # Check if doctor ID already exists
    if doctor_id in doctors:
        print("\nError: Doctor with this ID already exists!")
        return False
    
    # Create new doctor
    new_doctor = Doctor(doctor_id, name, address, mobile, specialization)
    doctors[doctor_id] = new_doctor
    print(f"\nDoctor {name} registered successfully!")
    return True


# Function to view one doctor
def view_one_doctor(doctors, doctor_id):
    """Show details of a specific doctor"""
    # Check if doctor exists
    if doctor_id not in doctors:
        print("\nError: Doctor not found!")
        return
    
    doctor = doctors[doctor_id]
    print("\n" + "="*60)
    print("DOCTOR DETAILS")
    print("="*60)
    print(f"Doctor ID: {doctor.doctor_id}")
    print(f"Name: {doctor.name}")
    print(f"Address: {doctor.address}")
    print(f"Mobile: {doctor.mobile}")
    print(f"Specialization: {doctor.specialization}")
    print(f"Number of Patients: {len(doctor.patients)}")
    print("="*60)


# Function to view all doctors
def view_all_doctors(doctors):
    """Show list of all doctors"""
    if len(doctors) == 0:
        print("\nNo doctors in the system!")
        return
    
    print("\n" + "="*80)
    print("ALL DOCTORS")
    print("="*80)
    print("ID        Name                Specialization      Mobile          Patients")
    print("-"*80)
    
    for doctor_id in doctors:
        doctor = doctors[doctor_id]
        print(f"{doctor.doctor_id:10} {doctor.name:20} {doctor.specialization:20} {doctor.mobile:15} {len(doctor.patients)}")
    
    print("="*80)


# Function to update doctor information
def update_doctor(doctors, doctor_id):
    """Update doctor's information"""
    # Check if doctor exists
    if doctor_id not in doctors:
        print("\nError: Doctor not found!")
        return False
    
    doctor = doctors[doctor_id]
    
    print(f"\nCurrent Name: {doctor.name}")
    new_name = input("Enter New Name (or press Enter to skip): ")
    if new_name:
        doctor.name = new_name
    
    print(f"Current Address: {doctor.address}")
    new_address = input("Enter New Address (or press Enter to skip): ")
    if new_address:
        doctor.address = new_address
    
    print(f"Current Mobile: {doctor.mobile}")
    new_mobile = input("Enter New Mobile (or press Enter to skip): ")
    if new_mobile:
        doctor.mobile = new_mobile
    
    print(f"Current Specialization: {doctor.specialization}")
    new_specialization = input("Enter New Specialization (or press Enter to skip): ")
    if new_specialization:
        doctor.specialization = new_specialization
    
    print("\nDoctor information updated successfully!")
    return True


# Function to delete a doctor
def delete_doctor(doctors, patients, doctor_id):
    """Remove a doctor from the system"""
    # Check if doctor exists
    if doctor_id not in doctors:
        print("\nError: Doctor not found!")
        return False
    
    doctor = doctors[doctor_id]
    
    # Remove doctor from all assigned patients
    for patient_id in doctor.patients:
        if patient_id in patients:
            patients[patient_id].assigned_doctor_id = None
    
    # Delete the doctor
    del doctors[doctor_id]
    print(f"\nDoctor {doctor.name} deleted successfully!")
    return True


# Function to show doctor's patients
def show_doctor_patients(doctors, patients, doctor_id):
    """Show all patients assigned to this doctor"""
    # Check if doctor exists
    if doctor_id not in doctors:
        print("\nError: Doctor not found!")
        return
    
    doctor = doctors[doctor_id]
    
    if len(doctor.patients) == 0:
        print(f"\nNo patients assigned to Dr. {doctor.name}!")
        return
    
    print("\n" + "="*100)
    print(f"PATIENTS OF DR. {doctor.name.upper()}")
    print("="*100)
    print("ID        Name                Surname         Age   Illness             Appointments")
    print("-"*100)
    
    for patient_id in doctor.patients:
        if patient_id in patients:
            patient = patients[patient_id]
            print(f"{patient.patient_id:10} {patient.name:20} {patient.surname:15} {patient.age:5} {patient.illness_type:20} {len(patient.appointments)}")
    
    print("="*100)
