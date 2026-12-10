from lookup import patient_name, patient_age
from med_location import location_cart, location_room
from medpass_schedule import days_week, times_day
from nurse_name import nurse_name

med_name = input("Enter your name to start the med pass : ")

if med_name in nurse_name:
    print(f"Welcome, {med_name}!")
else:
    print("Sorry, you are not on the nurse list.")
    exit()

chosen_day = input("Enter the day of the week : ")

for day in range(len(days_week)):
    if days_week[day] == chosen_day:
        print(f"{chosen_day}")

        for time in range(len(times_day)):
            nurse = nurse_name[(day + time) % len(nurse_name)]
            print(f"\n{times_day[time]} - Nurse: {nurse}")

            for i in range(len(patient_name)):
                room = location_room[i % len(location_room)]
                cart = location_cart[i % len(location_cart)]
                print(
                    f"   {patient_name[i]} ({patient_age[i]}) - {room}, {cart}")
