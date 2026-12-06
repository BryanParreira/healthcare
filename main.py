from lookup import Patient, PatientList
from med_location import location_cart, location_room
from medpass_schedule import days_week, build_schedule
from nurse_name import load_nurses, save_nurses

LOG_FILE = "medpass_log.txt"


def write_log(nurse, action):
    with open(LOG_FILE, "a") as file:
        file.write(f"{nurse}: {action}\n")


def ask_name(prompt):
    while True:
        name = input(prompt).strip()
        if name and "," not in name:
            return name
        print("Enter a name without commas.")


def ask_age():
    while True:
        try:
            age = int(input("Enter age : "))
            if 0 <= age <= 120:
                return age
            print("Age must be from 0 to 120.")
        except ValueError:
            print("Please enter a whole number.")


def ask_choice(options):
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")

    while True:
        try:
            number = int(input("Enter a number : "))
            if number < 1:
                raise IndexError
            return options[number - 1]
        except ValueError:
            print("Please enter a whole number.")
        except IndexError:
            print("That number is not on the list.")


def ask_day():
    while True:
        day = input("Enter the day of the week : ").strip().title()
        if day in days_week:
            return day
        print("Invalid day. Try again.")


def view_schedule(nurse, nurses, patients):
    day = ask_day()
    print(build_schedule(day, nurses, patients))
    write_log(nurse, f"viewed {day} schedule")


def save_schedule(nurse, nurses, patients):
    day = ask_day()
    file_name = f"schedule_{day.lower()}.txt"
    with open(file_name, "w") as file:
        file.write(build_schedule(day, nurses, patients) + "\n")
    print(f"Saved to {file_name}")
    write_log(nurse, f"saved {file_name}")


def add_patient(nurse, patients):
    name = ask_name("Enter patient name : ")
    if patients.find(name):
        print("That patient is already on the list.")
        return

    age = ask_age()
    print("Choose a room")
    room = ask_choice(location_room)
    print("Choose a cart drawer")
    cart = ask_choice(location_cart)

    patients.add(Patient(name, age, room, cart))
    patients.save()
    print(f"{name} added.")
    write_log(nurse, f"added patient {name}")


def edit_patient(nurse, patients):
    patient = patients.find(ask_name("Enter patient name : "))
    if patient is None:
        print("Patient not found.")
        return

    print(patient)
    patient.set_age(ask_age())
    print("Choose a room")
    patient.set_room(ask_choice(location_room))
    print("Choose a cart drawer")
    patient.set_cart(ask_choice(location_cart))

    patients.save()
    print(f"Updated: {patient}")
    write_log(nurse, f"edited patient {patient.get_name()}")


def remove_patient(nurse, patients):
    patient = patients.find(ask_name("Enter patient name : "))
    if patient is None:
        print("Patient not found.")
        return

    answer = input(f"Remove {patient.get_name()}? (y/n) : ").strip().lower()
    if answer == "y":
        patients.remove(patient)
        patients.save()
        print("Patient removed.")
        write_log(nurse, f"removed patient {patient.get_name()}")
    else:
        print("Nothing was removed.")


def show_patients(patients):
    if len(patients) == 0:
        print("There are no patients.")
        return

    for patient in patients:
        print(patient)
    print(f"Total patients: {len(patients)}")
    print(f"Average age: {patients.average_age():.1f}")


def add_nurse(nurse, nurses):
    name = ask_name("Enter nurse name : ").title()
    if name in nurses:
        print("That nurse is already on the list.")
        return

    nurses.append(name)
    save_nurses(nurses)
    print(f"{name} added.")
    write_log(nurse, f"added nurse {name}")


def remove_nurse(nurse, nurses):
    name = ask_name("Enter nurse name : ").title()
    if name == nurse:
        print("You cannot remove yourself.")
    elif name not in nurses:
        print("Nurse not found.")
    elif input(f"Remove {name}? (y/n) : ").strip().lower() == "y":
        nurses.remove(name)
        save_nurses(nurses)
        print("Nurse removed.")
        write_log(nurse, f"removed nurse {name}")
    else:
        print("Nothing was removed.")


def show_log():
    try:
        with open(LOG_FILE, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("The log is empty.")


def show_menu():
    menu = {
        "1": "View schedule",
        "2": "Save schedule to a file",
        "3": "Show patients",
        "4": "Add patient",
        "5": "Edit patient",
        "6": "Remove patient",
        "7": "Add nurse",
        "8": "Remove nurse",
        "9": "Show log",
        "0": "Quit",
    }

    print()
    for key, value in menu.items():
        print(f"{key}. {value}")


def main():
    patients = PatientList()
    try:
        nurses = load_nurses()
        patients.load()
    except FileNotFoundError as error:
        print(f"Missing file: {error.filename}")
        return
    except ValueError:
        print("patients.csv has a bad line. Please fix it and try again.")
        return

    nurse = input("Enter your name to start the med pass : ").strip().title()
    if nurse not in nurses:
        print("Sorry, you are not on the nurse list.")
        return

    print(f"Welcome, {nurse}!")
    write_log(nurse, "started med pass")

    while True:
        show_menu()
        choice = input("Choose an option : ").strip()

        if choice == "1":
            view_schedule(nurse, nurses, patients)
        elif choice == "2":
            save_schedule(nurse, nurses, patients)
        elif choice == "3":
            show_patients(patients)
        elif choice == "4":
            add_patient(nurse, patients)
        elif choice == "5":
            edit_patient(nurse, patients)
        elif choice == "6":
            remove_patient(nurse, patients)
        elif choice == "7":
            add_nurse(nurse, nurses)
        elif choice == "8":
            remove_nurse(nurse, nurses)
        elif choice == "9":
            show_log()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


main()
