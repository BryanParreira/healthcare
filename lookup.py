PATIENT_FILE = "patients.csv"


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
        return self.name.lower() == other.name.lower()

    def __str__(self):
        return f"{self.name} ({self.age}) - {self.room}, {self.cart}"


class PatientList:
    def __init__(self):
        self.patients = []

    def load(self):
        with open(PATIENT_FILE, "r") as file:
            next(file)
            for line in file:
                if line.strip():
                    name, age, room, cart = line.strip().split(",")
                    self.patients.append(Patient(name, int(age), room, cart))

    def save(self):
        with open(PATIENT_FILE, "w") as file:
            file.write("name,age,room,cart\n")
            for patient in self.patients:
                file.write(
                    f"{patient.get_name()},{patient.get_age()},"
                    f"{patient.get_room()},{patient.get_cart()}\n")

    def find(self, name):
        for patient in self.patients:
            if patient.get_name().lower() == name.lower():
                return patient
        return None

    def add(self, patient):
        if patient in self.patients:
            return False
        self.patients.append(patient)
        return True

    def remove(self, patient):
        self.patients.remove(patient)

    def average_age(self):
        total = 0
        for patient in self.patients:
            total += patient.get_age()
        return total / len(self.patients)

    def __len__(self):
        return len(self.patients)

    def __iter__(self):
        return iter(self.patients)
