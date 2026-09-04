from lookup import patient_name, patient_age
from med_location import location_cart, location_room
from medpass_schedule import days_week, times_day

nurse_name = input("Enter your name to start the med pass: ")

print(f"Welcome, {nurse_name}! Here is today's patient list and their age: {patient_name}, {patient_age}")

location = input("Enter the wing you are working today: ")
print(f"Here are the possible locations: {location_cart}, {location_room}")
