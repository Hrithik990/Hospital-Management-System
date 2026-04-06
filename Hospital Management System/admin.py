"""
Admin Module
This file has the admin class and all the admin functions
Created for my Level 4 assignment
"""

import json
import os
import datetime

# Admin class - keeps track of admin details
class Admin:
    def __init__(self, username, password, name, address):
        self.username = username
        self.password = password
        self.name = name
        self.address = address
    
    # this function converts admin to dictionary so we can save it
    def to_dict(self):
        admin_dict = {
            'username': self.username,
            'password': self.password,
            'name': self.name,
            'address': self.address
        }
        return admin_dict


# Function to check if admin login is correct
def check_admin_login(admins, username, password):
    # check if username exists in the admins dictionary
    if username in admins:
        admin = admins[username]
        # now check if password matches
        if admin.password == password:
            return admin
    # if we get here, login failed
    return None


# Update admin's own information (name and address only)
def update_admin_info(admin):
    print("\n--- UPDATE MY INFORMATION ---")
    print("Current Name:", admin.name)
    new_name = input("Enter New Name (leave blank to skip): ")
    # only update if user entered something
    if new_name != "":
        admin.name = new_name
    
    print("Current Address:", admin.address)
    new_address = input("Enter New Address (leave blank to skip): ")
    if new_address != "":
        admin.address = new_address
    
    print("\nYour information has been updated!")


# Show all discharged patients
def show_discharged_patients(discharged_patients):
    # first check if there are any discharged patients
    if len(discharged_patients) == 0:
        print("\nNo discharged patients found!")
        return
    
    # print header
    print("\n" + "="*80)
    print("DISCHARGED PATIENTS LIST")
    print("="*80)
    print("ID        Name                Surname         Age   Illness")
    print("-"*80)
    
    # loop through all discharged patients and print their details
    for patient_id in discharged_patients:
        p = discharged_patients[patient_id]
        print(f"{p.patient_id:10} {p.name:20} {p.surname:15} {p.age:5} {p.illness_type}")
    
    print("="*80)


# Save all doctors to a text file
def print_doctors_to_file(doctors):
    # create filename with timestamp
    now = datetime.datetime.now()
    filename = f"all_doctors_{now.year}{now.month}{now.day}_{now.hour}{now.minute}.txt"
    
    # open the file for writing
    f = open(filename, 'w')
    f.write("="*80 + "\n")
    f.write("ALL DOCTORS REPORT\n")
    f.write("="*80 + "\n\n")
    
    # write each doctor's details
    for doc_id in doctors:
        doc = doctors[doc_id]
        f.write(f"Doctor ID: {doc.doctor_id}\n")
        f.write(f"Name: {doc.name}\n")
        f.write(f"Address: {doc.address}\n")
        f.write(f"Mobile: {doc.mobile}\n")
        f.write(f"Specialization: {doc.specialization}\n")
        f.write(f"Number of Patients: {len(doc.patients)}\n")
        f.write("-"*80 + "\n\n")
    
    f.close()
    print(f"\nAll doctors have been saved to file: {filename}")


# Save all patients to a text file
def print_patients_to_file(patients, doctors):
    # create filename with current date and time
    now = datetime.datetime.now()
    filename = f"all_patients_{now.year}{now.month}{now.day}_{now.hour}{now.minute}.txt"
    
    # open file
    f = open(filename, 'w')
    f.write("="*80 + "\n")
    f.write("ALL PATIENTS REPORT\n")
    f.write("="*80 + "\n\n")
    
    # go through each patient
    for pat_id in patients:
        pat = patients[pat_id]
        f.write(f"Patient ID: {pat.patient_id}\n")
        f.write(f"Name: {pat.name}\n")
        f.write(f"Surname: {pat.surname}\n")
        f.write(f"Age: {pat.age}\n")
        f.write(f"Address: {pat.address}\n")
        f.write(f"Mobile: {pat.mobile}\n")
        f.write(f"Symptoms: {pat.symptoms}\n")
        f.write(f"Illness Type: {pat.illness_type}\n")
        
        # check if patient has a doctor assigned
        if pat.assigned_doctor_id != None and pat.assigned_doctor_id in doctors:
            doc = doctors[pat.assigned_doctor_id]
            f.write(f"Assigned Doctor: Dr. {doc.name} (ID: {doc.doctor_id})\n")
        else:
            f.write(f"Assigned Doctor: Not assigned\n")
        
        f.write(f"Number of Appointments: {len(pat.appointments)}\n")
        f.write("-"*80 + "\n\n")
    
    f.close()
    print(f"\nAll patients saved to: {filename}")


# Generate management report with all the required statistics
def create_management_report(doctors, patients):
    """
    This creates the management report showing:
    a) Total doctors
    b) Patients per doctor
    c) Appointments per month for each doctor
    d) Patients grouped by illness
    """
    
    print("\n" + "="*80)
    print("MANAGEMENT REPORT")
    print("="*80 + "\n")
    
    # Part a - count total doctors
    total_docs = len(doctors)
    print(f"a) Total Number of Doctors in System: {total_docs}\n")
    
    # Part b - show patients per doctor
    print("b) Total Patients Per Doctor:")
    print("-"*80)
    for doc_id in doctors:
        doc = doctors[doc_id]
        num_patients = len(doc.patients)
        print(f"   Dr. {doc.name} (ID: {doc_id}): {num_patients} patients")
    print()
    
    # Part c - appointments per month for each doctor
    print("c) Appointments Per Month Per Doctor:")
    print("-"*80)
    for doc_id in doctors:
        doc = doctors[doc_id]
        print(f"\n   Dr. {doc.name} (ID: {doc_id}):")
        
        # create dictionary to count appointments by month
        month_count = {}
        
        # go through each patient of this doctor
        for pat_id in doc.patients:
            if pat_id in patients:
                pat = patients[pat_id]
                # go through each appointment
                for appt in pat.appointments:
                    # get the month (first 7 characters like "2024-01")
                    month = appt[:7]
                    # add to count
                    if month in month_count:
                        month_count[month] = month_count[month] + 1
                    else:
                        month_count[month] = 1
        
        # print the counts
        if len(month_count) > 0:
            for month in sorted(month_count.keys()):
                print(f"      {month}: {month_count[month]} appointments")
        else:
            print(f"      No appointments recorded")
    print()
    
    # Part d - count patients by illness type
    print("d) Patients by Illness Type:")
    print("-"*80)
    
    # create dictionary for illness counts
    illness_count = {}
    
    # count each illness
    for pat_id in patients:
        pat = patients[pat_id]
        illness = pat.illness_type
        
        if illness in illness_count:
            illness_count[illness] = illness_count[illness] + 1
        else:
            illness_count[illness] = 1
    
    # print the results
    for illness in sorted(illness_count.keys()):
        count = illness_count[illness]
        print(f"   {illness}: {count} patients")
    
    print("\n" + "="*80)
    
    # also save report to file
    now = datetime.datetime.now()
    filename = f"management_report_{now.year}{now.month}{now.day}_{now.hour}{now.minute}.txt"
    
    f = open(filename, 'w')
    f.write("="*80 + "\n")
    f.write("MANAGEMENT REPORT\n")
    f.write("="*80 + "\n\n")
    
    f.write(f"a) Total Doctors: {total_docs}\n\n")
    
    f.write("b) Patients Per Doctor:\n")
    for doc_id in doctors:
        doc = doctors[doc_id]
        f.write(f"   Dr. {doc.name}: {len(doc.patients)} patients\n")
    f.write("\n")
    
    f.write("c) Appointments Per Month:\n")
    for doc_id in doctors:
        doc = doctors[doc_id]
        f.write(f"\n   Dr. {doc.name}:\n")
        month_count = {}
        for pat_id in doc.patients:
            if pat_id in patients:
                pat = patients[pat_id]
                for appt in pat.appointments:
                    month = appt[:7]
                    if month in month_count:
                        month_count[month] = month_count[month] + 1
                    else:
                        month_count[month] = 1
        if len(month_count) > 0:
            for month in sorted(month_count.keys()):
                f.write(f"      {month}: {month_count[month]} appointments\n")
        else:
            f.write(f"      No appointments\n")
    f.write("\n")
    
    f.write("d) Patients by Illness:\n")
    for illness in sorted(illness_count.keys()):
        f.write(f"   {illness}: {illness_count[illness]} patients\n")
    
    f.close()
    
    print(f"\nReport has been saved to: {filename}")