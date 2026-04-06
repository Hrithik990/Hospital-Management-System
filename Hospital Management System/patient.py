"""
Patient Module
Contains Patient class and patient functions
Level 4 Assignment
"""

# Function to add a new patient
def add_patient(patients, patient_id, name, surname, address, mobile, age, symptoms, illness_type):
    """Register a new patient in the system"""
    # Check if patient ID already exists
    if patient_id in patients:
        print("\nError: Patient with this ID already exists!")
        return False
    
    # Create new patient
    new_patient = Patient(patient_id, name, surname, address, mobile, age, symptoms, illness_type)
    patients[patient_id] = new_patient
    print(f"\nPatient {name} {surname} registered successfully!")
    return True


# Patient class - stores all patient information
class Patient:
    def __init__(self, patient_id, name, surname, address, mobile, age, symptoms, illness_type):
        self.patient_id = patient_id
        self.name = name
        self.surname = surname  # for family grouping
        self.address = address
        self.mobile = mobile
        self.age = age
        self.symptoms = symptoms
        self.illness_type = illness_type
        self.assigned_doctor_id = None  # will be set when doctor is assigned
        self.appointments = []  # list of appointment dates
    
    def to_dict(self):
        # convert patient to dictionary so we can save to file
        patient_dict = {
            'patient_id': self.patient_id,
            'name': self.name,
            'surname': self.surname,
            'address': self.address,
            'mobile': self.mobile,
            'age': self.age,
            'symptoms': self.symptoms,
            'illness_type': self.illness_type,
            'assigned_doctor_id': self.assigned_doctor_id,
            'appointments': self.appointments
        }
        return patient_dict


# view a single patient's details
def view_one_patient(patients, doctors, patient_id):
    # check if patient exists
    if patient_id not in patients:
        print("\nError: Patient not found!")
        return
    
    p = patients[patient_id]
    # display patient information
    print("\n" + "="*60)
    print("PATIENT DETAILS")
    print("="*60)
    print(f"Patient ID: {p.patient_id}")
    print(f"Name: {p.name}")
    print(f"Surname: {p.surname}")
    print(f"Age: {p.age}")
    print(f"Address: {p.address}")
    print(f"Mobile: {p.mobile}")
    print(f"Symptoms: {p.symptoms}")
    print(f"Illness Type: {p.illness_type}")
    
    # check if patient has assigned doctor
    if p.assigned_doctor_id != None and p.assigned_doctor_id in doctors:
        doc = doctors[p.assigned_doctor_id]
        print(f"Assigned Doctor: Dr. {doc.name} (ID: {doc.doctor_id})")
    else:
        print(f"Assigned Doctor: Not assigned")
    
    print(f"Number of Appointments: {len(p.appointments)}")
    print("="*60)


# view all patients in the system
def view_all_patients(patients):
    # check if there are any patients
    if len(patients) == 0:
        print("\nNo patients in the system!")
        return
    
    # print header
    print("\n" + "="*100)
    print("ALL PATIENTS")
    print("="*100)
    print("ID        Name                Surname         Age   Illness             Doctor ID")
    print("-"*100)
    
    # loop through each patient
    for pat_id in patients:
        p = patients[pat_id]
        doc_id = p.assigned_doctor_id if p.assigned_doctor_id != None else "Not Assigned"
        print(f"{p.patient_id:10} {p.name:20} {p.surname:15} {p.age:5} {p.illness_type:20} {doc_id}")
    
    print("="*100)


# assign a doctor to a patient
def assign_doctor_to_patient(patients, doctors, patient_id, doctor_id):
    # check if patient exists
    if patient_id not in patients:
        print("\nError: Patient not found!")
        return False
    
    # check if doctor exists
    if doctor_id not in doctors:
        print("\nError: Doctor not found!")
        return False
    
    p = patients[patient_id]
    doc = doctors[doctor_id]
    
    # if patient already has a doctor, remove them from that doctor's list first
    if p.assigned_doctor_id != None and p.assigned_doctor_id in doctors:
        old_doc = doctors[p.assigned_doctor_id]
        if patient_id in old_doc.patients:
            old_doc.patients.remove(patient_id)
    
    # now assign the new doctor
    p.assigned_doctor_id = doctor_id
    if patient_id not in doc.patients:
        doc.patients.append(patient_id)
    
    print(f"\nPatient {p.name} has been assigned to Dr. {doc.name}!")
    return True


# move a patient from one doctor to another
def move_patient_to_another_doctor(patients, doctors, patient_id, new_doctor_id):
    # this is basically the same as assigning a doctor
    return assign_doctor_to_patient(patients, doctors, patient_id, new_doctor_id)


# discharge a patient (remove from active patients)
def discharge_patient(patients, discharged_patients, doctors, patient_id):
    # check if patient exists
    if patient_id not in patients:
        print("\nError: Patient not found!")
        return False
    
    p = patients[patient_id]
    
    # remove patient from their doctor's list
    if p.assigned_doctor_id != None and p.assigned_doctor_id in doctors:
        doc = doctors[p.assigned_doctor_id]
        if patient_id in doc.patients:
            doc.patients.remove(patient_id)
    
    # move patient to discharged list
    discharged_patients[patient_id] = p
    # remove from active patients
    del patients[patient_id]
    
    print(f"\nPatient {p.name} has been discharged!")
    return True


# view patients by surname (family grouping)
def view_family_patients(patients, surname):
    # find all patients with this surname
    family = []
    for pat_id in patients:
        p = patients[pat_id]
        if p.surname.lower() == surname.lower():
            family.append(p)
    
    # check if we found any
    if len(family) == 0:
        print(f"\nNo patients found with surname '{surname}'!")
        return
    
    # print the family members
    print("\n" + "="*100)
    print(f"PATIENTS WITH SURNAME: {surname.upper()}")
    print("="*100)
    print("ID        Name                Age   Illness             Doctor ID")
    print("-"*100)
    
    for p in family:
        doc_id = p.assigned_doctor_id if p.assigned_doctor_id != None else "Not Assigned"
        print(f"{p.patient_id:10} {p.name:20} {p.age:5} {p.illness_type:20} {doc_id}")
    
    print("="*100)


# view all families (all patients grouped by surname)
def view_all_families(patients):
    # check if there are any patients
    if len(patients) == 0:
        print("\nNo patients in the system!")
        return
    
    # create dictionary to group patients by surname
    families = {}
    for pat_id in patients:
        p = patients[pat_id]
        surname = p.surname
        # if this surname not in dict yet, add it
        if surname not in families:
            families[surname] = []
        # add this patient to their family group
        families[surname].append(p)
    
    # print all families
    print("\n" + "="*100)
    print("PATIENTS GROUPED BY FAMILY (SURNAME)")
    print("="*100)
    
    # go through each family
    for surname in sorted(families.keys()):
        print(f"\nFamily: {surname.upper()}")
        print("-"*100)
        print("ID        Name                Age   Illness             Doctor ID")
        print("-"*100)
        
        # print each member of this family
        for p in families[surname]:
            doc_id = p.assigned_doctor_id if p.assigned_doctor_id != None else "Not Assigned"
            print(f"{p.patient_id:10} {p.name:20} {p.age:5} {p.illness_type:20} {doc_id}")
    
    print("="*100)


# show patient their assigned doctor (for patient login)
def show_my_doctor(patients, doctors, patient_id):
    # check if patient exists
    if patient_id not in patients:
        print("\nError: Patient not found!")
        return
    
    p = patients[patient_id]
    
    print("\n" + "="*60)
    print("MY ASSIGNED DOCTOR")
    print("="*60)
    
    # check if patient has a doctor
    if p.assigned_doctor_id != None and p.assigned_doctor_id in doctors:
        doc = doctors[p.assigned_doctor_id]
        print(f"Doctor ID: {doc.doctor_id}")
        print(f"Name: Dr. {doc.name}")
        print(f"Specialization: {doc.specialization}")
        print(f"Mobile: {doc.mobile}")
        print(f"Address: {doc.address}")
    else:
        print("You don't have a doctor assigned yet!")
    
    print("="*60)