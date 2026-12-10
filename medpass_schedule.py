days_week = ['Monday', 'Tuesday', 'Wednesday',
             'Thursday', 'Friday', 'Saturday', 'Sunday']
times_day = ['8:00 AM', '12:00 PM', '4:00 PM', '8:00 PM']


def print_schedule(day, nurses, patients):
    day_number = days_week.index(day)
    print(day)

    for time in range(len(times_day)):
        nurse = nurses[(day_number + time) % len(nurses)]
        print(f"\n{times_day[time]} - Nurse: {nurse}")

        for patient in patients.patients:
            print(f"   {patient}")
