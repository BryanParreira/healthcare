patient_name = ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Brown', 'Charlie Davis',
                'Emily Wilson', 'David Lee', 'Sarah Clark', 'Michael Lewis', 'Olivia Walker']
patient_age = [45, 38, 52, 41, 29, 33, 47, 26, 55, 30]


class Patient:
    def __init__(self, name, age, room, cart):
        self.name = name
        self.age = age
        self.room = room
        self.cart = cart

    def get_name(self):
        return self.name

    def get_age(self):
        return self.age

    def set_age(self, age):
        self.age = age

    def get_room(self):
        return self.room

    def set_room(self, room):
        self.room = room

    def get_cart(self):
        return self.cart

    def set_cart(self, cart):
        self.cart = cart

    def __eq__(self, other):
        return self.name == other.name

    def __str__(self):
        return f"{self.name} ({self.age}) - {self.room}, {self.cart}"


class PatientList:
    def __init__(self):
        self.patients = []

    def add(self, patient):
        self.patients.append(patient)

    def find(self, name):
        for patient in self.patients:
            if patient.get_name() == name:
                return patient
        return None

    def remove(self, patient):
        self.patients.remove(patient)

    def average_age(self):
        total = 0
        for patient in self.patients:
            total += patient.get_age()
        return total / len(self.patients)
