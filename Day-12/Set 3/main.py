from abc import ABC, abstractmethod
from enum import Enum

# 1. Visit Type Enum
class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"

# 2. Patient Class
class Patient:

    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


# 3. Doctor Class
class Doctor:

    def __init__(self, doctor_id, name, department):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department


# 4. Abstract Visit Class
class Visit(ABC):

    def __init__(self, visit_id, patient, doctor, visit_type):
        self.visit_id = visit_id
        self.patient = patient
        self.doctor = doctor
        self.visit_type = visit_type

    @property
    def patient_id(self):
        return self.patient.patient_id

    @abstractmethod
    def calculate_bill(self):
        pass

    def display_bill(self):
        print(
            f"{self.visit_id:<10} "
            f"{self.patient.name:<15} "
            f"{self.doctor.department:<15} "
            f"{self.visit_type.value:<12} "
            f"Rs.{self.calculate_bill():.2f}"
        )


# 5. Outpatient Visit
class OutPatientVisit(Visit):

    def __init__(self, visit_id, patient, doctor, consultation_fee):
        super().__init__(
            visit_id, patient, doctor, VisitType.OUTPATIENT
        )
        self.consultation_fee = consultation_fee

    def calculate_bill(self):
        return self.consultation_fee


# 6. Inpatient Visit
class InPatientVisit(Visit):

    def __init__(self, visit_id, patient, doctor,
                 days, daily_charge):
        super().__init__(
            visit_id, patient, doctor, VisitType.INPATIENT
        )
        self.days = days
        self.daily_charge = daily_charge

    def calculate_bill(self):
        return self.days * self.daily_charge


# 7. Emergency Visit
class EmergencyVisit(Visit):

    def __init__(self, visit_id, patient, doctor,
                 treatment_charge, surcharge):
        super().__init__(
            visit_id, patient, doctor, VisitType.EMERGENCY
        )
        self.treatment_charge = treatment_charge
        self.surcharge = surcharge

    def calculate_bill(self):
        return self.treatment_charge + self.surcharge


# 8. Create Patients
patient1 = Patient("P001", "Arun")
patient2 = Patient("P002", "Priya")
patient3 = Patient("P003", "Kumar")
patient4 = Patient("P004", "Divya")
patient5 = Patient("P005", "Rahul")
patient6 = Patient("P006", "Sneha")


# 9. Create Doctors
doctor1 = Doctor("D001", "Dr. Ravi", "Cardiology")
doctor2 = Doctor("D002", "Dr. Meena", "Orthopedics")
doctor3 = Doctor("D003", "Dr. Kumar", "Neurology")


# 10. Create Visits
visits = [

    OutPatientVisit("V001", patient1, doctor1, 800),

    InPatientVisit("V002", patient2, doctor2, 3, 2000),

    EmergencyVisit("V003", patient3, doctor3, 5000, 1500),

    OutPatientVisit("V004", patient4, doctor2, 1000),

    InPatientVisit("V005", patient5, doctor1, 5, 2500),

    EmergencyVisit("V006", patient6, doctor3, 7000, 2000)
]


# 11. Polymorphic Billing Report
print("\n" + "=" * 75)
print("                       HOSPITAL BILLING REPORT")
print("=" * 75)

print(
    f"{'VISIT ID':<10} {'PATIENT':<15} "
    f"{'DEPARTMENT':<15} {'VISIT TYPE':<12} {'BILL AMOUNT'}"
)

print("-" * 75)

total_revenue = 0

for visit in visits:
    visit.display_bill()
    total_revenue += visit.calculate_bill()

print("-" * 75)
print("Total Visits :", len(visits))
print(f"Total Revenue: Rs.{total_revenue:.2f}")


# 12. Individual Patient Bill
print("\n" + "=" * 75)
print("                       INDIVIDUAL PATIENT BILL")
print("=" * 75)

selected_visit = visits[0]

print("Patient ID    :", selected_visit.patient_id)
print("Patient Name  :", selected_visit.patient.name)
print("Doctor        :", selected_visit.doctor.name)
print("Department    :", selected_visit.doctor.department)
print("Visit Type    :", selected_visit.visit_type.value)
print("Total Bill    : Rs.", selected_visit.calculate_bill())


# 13. Nested List - Department-wise Monthly Totals
departments = ["Cardiology", "Orthopedics", "Neurology"]

monthly_totals = [

    [10000, 12000, 15000],  # Cardiology
    [8000, 10000, 9000],    # Orthopedics
    [15000, 13000, 17000]   # Neurology
]

print("\n" + "=" * 75)
print("                 DEPARTMENT-WISE MONTHLY COLLECTION")
print("=" * 75)

print(
    f"{'DEPARTMENT':<15} {'MONTH 1':<12} "
    f"{'MONTH 2':<12} {'MONTH 3':<12} {'TOTAL'}"
)

print("-" * 75)

# Row totals
for i in range(len(monthly_totals)):

    row_total = sum(monthly_totals[i])

    print(
        f"{departments[i]:<15} "
        f"{monthly_totals[i][0]:<12} "
        f"{monthly_totals[i][1]:<12} "
        f"{monthly_totals[i][2]:<12} "
        f"{row_total}"
    )

# Column totals
column_totals = [
    sum(row[col] for row in monthly_totals)
    for col in range(3)
]

print("-" * 75)

print(
    f"{'TOTAL':<15} "
    f"{column_totals[0]:<12} "
    f"{column_totals[1]:<12} "
    f"{column_totals[2]:<12} "
    f"{sum(column_totals)}"
)


# 14. Inheritance vs Composition Explanation
print("\n" + "=" * 75)
print("             INHERITANCE VS COMPOSITION")
print("=" * 75)

print("Wrong Design:")
print("Patient inheriting from Doctor is incorrect.")
print("A Patient is not a type of Doctor.")

print("\nCorrect Design:")
print("Visit HAS-A Patient.")
print("Visit HAS-A Doctor.")
print("Composition is used to associate both objects with a Visit.")
