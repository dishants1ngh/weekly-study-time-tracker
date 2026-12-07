import json
import os

DATA_FILE = "study_sessions.json"

# Day numbers: 1 = Monday, 7 = Sunday
DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}

# At least 10 sample sessions, across 3 subjects and 5 different days.
SAMPLE_SESSIONS = [
    {"day": 1, "subject": "Python", "minutes": 45},
    {"day": 1, "subject": "Mathematics", "minutes": 30},
    {"day": 2, "subject": "Cybersecurity", "minutes": 60},
    {"day": 2, "subject": "Python", "minutes": 40},
    {"day": 3, "subject": "Mathematics", "minutes": 50},
    {"day": 3, "subject": "Cybersecurity", "minutes": 35},
    {"day": 4, "subject": "Python", "minutes": 55},
    {"day": 5, "subject": "Mathematics", "minutes": 40},
    {"day": 6, "subject": "Cybersecurity", "minutes": 70},
    {"day": 7, "subject": "Python", "minutes": 25}
]


def save_sessions(sessions):
    """Save all study sessions to a JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(sessions, file, indent=4)


def load_sessions():
    """Load saved sessions, or create the sample data on the first run."""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                sessions = json.load(file)
            if isinstance(sessions, list):
                return sessions
        except (json.JSONDecodeError, OSError):
            print("Could not read the saved data. Starting with sample sessions.")

    sessions = [session.copy() for session in SAMPLE_SESSIONS]
    save_sessions(sessions)
    return sessions


def add_session(sessions):
    """Ask the user for session details and add a valid session."""
    print("\n--- Add a Study Session ---")

    try:
        day = int(input("Enter day (1 = Monday, 7 = Sunday): "))
        if day not in DAYS:
            print("Invalid day. Please enter a number from 1 to 7.")
            return

        subject = input("Enter subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))
        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return

        sessions.append({
            "day": day,
            "subject": subject,
            "minutes": minutes
        })
        save_sessions(sessions)
        print("Study session added and saved successfully.")

    except ValueError:
        print("Invalid input. Day and minutes must be whole numbers.")


def view_sessions(sessions):
    """Display every saved study session."""
    print("\n--- Saved Study Sessions ---")

    if not sessions:
        print("No study sessions have been recorded yet.")
        return

    print(f"{'No.':<5}{'Day':<15}{'Subject':<22}{'Minutes':>10}")
    print("-" * 52)

    for number, session in enumerate(sessions, start=1):
        day_name = DAYS.get(session["day"], "Unknown")
        print(
            f"{number:<5}{day_name:<15}"
            f"{session['subject']:<22}{session['minutes']:>10}"
        )


def show_summary(sessions):
    """Display total, subject-wise, and day-wise study time."""
    print("\n--- Weekly Study Summary ---")

    if not sessions:
        print("No data available to summarize.")
        return

    total_minutes = sum(session["minutes"] for session in sessions)
    print(f"Total study time: {total_minutes} minutes "
          f"({total_minutes / 60:.2f} hours)")
    print(f"Number of study sessions: {len(sessions)}")

    subject_totals = {}
    day_totals = {day: 0 for day in DAYS}

    for session in sessions:
        subject = session["subject"]
        subject_totals[subject] = (
            subject_totals.get(subject, 0) + session["minutes"]
        )
        day_totals[session["day"]] += session["minutes"]

    print("\nSubject-wise study time:")
    for subject, minutes in sorted(subject_totals.items()):
        print(f"- {subject}: {minutes} minutes")

    print("\nDay-wise study time:")
    for day, day_name in DAYS.items():
        print(f"- {day_name}: {day_totals[day]} minutes")


def display_charts(sessions):
    """Display subject-wise and day-wise bar charts using Matplotlib."""
    if not sessions:
        print("No data available to create charts.")
        return

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nMatplotlib is not installed.")
        print("Install it by running: python -m pip install matplotlib")
        return

    subject_totals = {}
    day_totals = {day: 0 for day in DAYS}

    for session in sessions:
        subject = session["subject"]
        subject_totals[subject] = (
            subject_totals.get(subject, 0) + session["minutes"]
        )
        day_totals[session["day"]] += session["minutes"]

    # Chart 1: Total study time for each subject
    plt.figure(figsize=(9, 5))
    plt.bar(subject_totals.keys(), subject_totals.values())
    plt.title("Weekly Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Minutes Studied")
    plt.tight_layout()

    # Chart 2: Total study time for each day
    plt.figure(figsize=(9, 5))
    day_names = [DAYS[day] for day in DAYS]
    minutes_by_day = [day_totals[day] for day in DAYS]
    plt.bar(day_names, minutes_by_day)
    plt.title("Weekly Study Time by Day")
    plt.xlabel("Day")
    plt.ylabel("Minutes Studied")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.show()


def main():
    sessions = load_sessions()

    while True:
        print("\n========== WEEKLY STUDY TIME TRACKER ==========")
        print("1. Add a study session")
        print("2. View saved sessions")
        print("3. Show weekly summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_session(sessions)
        elif choice == "2":
            view_sessions(sessions)
        elif choice == "3":
            show_summary(sessions)
        elif choice == "4":
            display_charts(sessions)
        elif choice == "5":
            save_sessions(sessions)
            print("Your study sessions have been saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()
