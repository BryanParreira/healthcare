NURSE_FILE = "nurses.txt"


def load_nurses():
    nurses = []
    with open(NURSE_FILE, "r") as file:
        for line in file:
            if line.strip():
                nurses.append(line.strip())
    return nurses


def save_nurses(nurses):
    with open(NURSE_FILE, "w") as file:
        for nurse in nurses:
            file.write(f"{nurse}\n")
