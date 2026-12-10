from lookup import Patient, PatientList, patient_name, patient_age
from med_location import location_cart, location_room
from medpass_schedule import days_week, print_schedule
from nurse_name import nurse_name


def build_patients():
    patients = PatientList()
    for i in range(len(patient_name)):
        room = location_room[i % len(location_room)]
        cart = location_cart[i % len(location_cart)]
        patients.add(Patient(patient_name[i], patient_age[i], room, cart))
    return patients


def ask_day():
    while True:
        day = input("Enter the day of the week : ").strip().title()
        if day in days_week:
            return day
        print("Invalid day. Try again.")


def main():
    med_name = input("Enter your name to start the med pass : ")

    if med_name not in nurse_name:
        print("Sorry, you are not on the nurse list.")
        return

    print(f"Welcome, {med_name}!")
    print_schedule(ask_day(), nurse_name, build_patients())


main()
