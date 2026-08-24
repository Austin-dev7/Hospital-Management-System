# Hospital Management System
# This program shows inheritance, encapsulation and other OOP concepts

class Person:
    # Base class for Person
    def __init__(self, name, age):
        self.name = name  # store name
        self.age = age    # store age
        
    def describe(self):
        return f"I am {self.name} and I am {self.age} years old"
    
    
class Patient(Person):
    # Patient inherits from Person
    def __init__(self, name, age, patient_id):
        super().__init__(name, age)
        self.__patient_id = patient_id  # private variable
        self.__balance = 0              # private variable for money
        
    def describe(self):
        # This overrides the describe method from Person
        return f"I am {self.name}, {self.age} years old. Patient ID: {self.__patient_id}"
    
    def add_funds(self, amount):
        # Add money to patient balance
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    def pay_bill(self, amount):
        # Pay bill if patient has enough money
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False
    
    def get_balance(self):
        # Return the current balance
        return self.__balance
    
    
class Doctor(Person):
    # Doctor also inherits from Person
    total_doctors = 0  # keeps count of all doctors
    
    def __init__(self, name, age, specialty):
        super().__init__(name, age)
        self.__specialty = specialty  # private variable
        Doctor.total_doctors += 1     # add 1 everytime new doctor is created
            
    @classmethod
    def get_total_doctors(cls):
        # Get total number of doctors
        return f"Total doctors: {cls.total_doctors}"
        
    def describe(self):
        # This also overrides describe method
        return f"I am Dr. {self.name}, {self.age} years old. Specialty: {self.__specialty}"
        
        
class Appointment:
    # An appointment contains a patient and a doctor
    def __init__(self, patient, doctor, date, fee):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.fee = fee
                
    @staticmethod
    def validate_fee(fee):
        # Check if fee is valid
        return True if fee >= 0 else False
    
    def __str__(self):
        # This makes printing look nice
        return f"Appointment: {self.patient.name} with Dr. {self.doctor.name} on {self.date}. Fee: ${self.fee}"
    

# Test the code
p1 = Patient("Austine", 20, "P001")
d1 = Doctor("Tunde", 40, "Cardiology")
a1 = Appointment(p1, d1, "2026-08-25", 5000)

print(p1.describe())
print(d1.describe())
print(a1)
print(Doctor.get_total_doctors())
print(Appointment.validate_fee(5000))

print("\n--- Billing Test ---")
p1.add_funds(10000)  
print(f"Balance: ${p1.get_balance()}")  
print(f"Paid 5000: {p1.pay_bill(5000)}")  
print(f"Balance: ${p1.get_balance()}")  
print(f"Paid 8000: {p1.pay_bill(8000)}")