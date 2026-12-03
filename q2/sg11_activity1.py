class Patient:
    def __init__(self, name, bill_amount):
        self.name = name
        self._bill_amount = bill_amount

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_bill_amount(self):
        return self._bill_amount

    def set_bill_amount(self, bill_amount):
        self._bill_amount = bill_amount

    def calculate_bill(self):
        return self._bill_amount

    def display_patient_type(self):
        print("Patient Type: Regular Patient")


class SeniorPatient(Patient):
    def calculate_bill(self):
        # 20% discount for senior citizens
        return self._bill_amount * 0.80

    def display_patient_type(self):
        print("Patient Type: Senior Citizen")


class PhilhealthPatient(Patient):
    def calculate_bill(self):
        # 15% discount for PhilHealth members
        return self._bill_amount * 0.85

    def display_patient_type(self):
        print("Patient Type: PhilHealth Member")


patient_list = [
    Patient("Juan Dela Cruz", 15000.00),
    SeniorPatient("Maria Santos", 15000.00),
    PhilhealthPatient("Pedro Reyes", 15000.00)
]

print("Hospital Billing System")
for p in patient_list:
    orig = p.get_bill_amount()
    final = p.calculate_bill()
    print(f"\nPatient Name: {p.get_name()}")
    p.display_patient_type()
    print(f"Original Bill: P{orig:,.2f}")
    print(f"Final Bill: P{final:,.2f}")