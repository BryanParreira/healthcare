days_week = ["Monday", "Tuesday", "Wednesday",
             "Thursday", "Friday", "Saturday", "Sunday"]
times_day = ["8:00 AM", "12:00 PM", "4:00 PM", "8:00 PM"]


def build_schedule(day, nurses, patients):
    day_number = days_week.index(day)
    lines = [day]

    for time_number, time in enumerate(times_day):
        nurse = nurses[(day_number + time_number) % len(nurses)]
        lines.append(f"\n{time} - Nurse: {nurse}")

        for patient in patients:
            lines.append(f"   {patient}")

    return "\n".join(lines)
