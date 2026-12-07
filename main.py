"""
Weekly Study Time Tracker
A menu-driven Python application to record and analyse weekly study time.
"""

from collections import defaultdict
import csv
from pathlib import Path

DATA_FILE = Path("study_sessions.csv")
DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}


def create_sample_data():
    """Create at least 10 sample sessions if the data file does not exist."""
    if DATA_FILE.exists():
        return

    sample_sessions = [
        [1, "Python", 45],
        [1, "Mathematics", 30],
        [2, "Physics", 60],
        [2, "Python", 40],
        [3, "Mathematics", 50],
        [3, "Cyber Security", 35],
        [4, "Python", 55],
        [5, "Physics", 45],
        [6, "Cyber Security", 60],
        [7, "Mathematics", 40],
        [7, "Python", 30],
    ]
    save_sessions(sample_sessions)


def save_sessions(sessions):
    """Save all sessions to a CSV file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["day", "subject", "minutes"])
        writer.writerows(sessions)


def load_sessions():
    """Load sessions from CSV. Return an empty list if the file is missing."""
    sessions = []
    if not DATA_FILE.exists():
        return sessions

    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                sessions.append([int(row["day"]), row["subject"], int(row["minutes"])])
            except (ValueError, KeyError):
                continue
    return sessions


def get_positive_integer(message, minimum, maximum=None):
    """Read and validate a whole-number input."""
    while True:
        try:
            value = int(input(message))
            if value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
            elif maximum is not None and value > maximum:
                print(f"Please enter a number from {minimum} to {maximum}.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def add_session():
    """Ask the user for a new study session and save it."""
    print("\n--- Add Study Session ---")
    day = get_positive_integer("Enter day (1=Monday ... 7=Sunday): ", 1, 7)

    while True:
        subject = input("Enter subject name: ").strip()
        if subject:
            break
        print("Subject cannot be empty.")

    minutes = get_positive_integer("Enter minutes studied: ", 1)
    sessions = load_sessions()
    sessions.append([day, subject.title(), minutes])
    save_sessions(sessions)
    print("Study session saved successfully!")


def view_sessions():
    """Display all saved study sessions."""
    print("\n--- Saved Study Sessions ---")
    sessions = load_sessions()
    if not sessions:
        print("No study sessions found.")
        return

    print(f"{'No.':<5}{'Day':<15}{'Subject':<22}{'Minutes':>10}")
    print("-" * 52)
    for index, (day, subject, minutes) in enumerate(sessions, start=1):
        print(f"{index:<5}{DAYS.get(day, 'Unknown'):<15}{subject:<22}{minutes:>10}")
    print("-" * 52)
    print(f"Total sessions: {len(sessions)}")


def show_summary():
    """Show total time, subject totals, and day totals."""
    print("\n--- Weekly Study Summary ---")
    sessions = load_sessions()
    if not sessions:
        print("No study sessions available.")
        return

    total_minutes = sum(session[2] for session in sessions)
    subject_totals = defaultdict(int)
    day_totals = defaultdict(int)

    for day, subject, minutes in sessions:
        subject_totals[subject] += minutes
        day_totals[day] += minutes

    print(f"Total study time: {total_minutes} minutes ({total_minutes / 60:.2f} hours)")
    print(f"Number of sessions: {len(sessions)}")
    print(f"Average session: {total_minutes / len(sessions):.1f} minutes")

    print("\nSubject-wise study time:")
    for subject, minutes in sorted(subject_totals.items()):
        print(f"  {subject}: {minutes} minutes")

    print("\nDay-wise study time:")
    for day in sorted(day_totals):
        print(f"  {DAYS[day]}: {day_totals[day]} minutes")


def display_charts():
    """Create and save a subject-wise bar chart and day-wise line chart."""
    print("\n--- Display Study Charts ---")
    sessions = load_sessions()
    if not sessions:
        print("No study sessions available to plot.")
        return

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib is not installed. Run: pip install -r requirements.txt")
        return

    subject_totals = defaultdict(int)
    day_totals = defaultdict(int)
    for day, subject, minutes in sessions:
        subject_totals[subject] += minutes
        day_totals[day] += minutes

    plt.figure(figsize=(8, 5))
    subjects = list(subject_totals.keys())
    subject_minutes = [subject_totals[s] for s in subjects]
    plt.bar(subjects, subject_minutes)
    plt.title("Weekly Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Minutes Studied")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig("subject_study_chart.png")
    plt.show()
    plt.close()

    plt.figure(figsize=(8, 5))
    day_names = [DAYS[day] for day in range(1, 8)]
    minutes_by_day = [day_totals.get(day, 0) for day in range(1, 8)]
    plt.plot(day_names, minutes_by_day, marker="o")
    plt.title("Daily Study Time During the Week")
    plt.xlabel("Day")
    plt.ylabel("Minutes Studied")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("daily_study_chart.png")
    plt.show()
    plt.close()

    print("Charts saved as subject_study_chart.png and daily_study_chart.png")


def main():
    """Run the menu until the user chooses Exit."""
    create_sample_data()
    while True:
        print("\n====================================")
        print("       WEEKLY STUDY TIME TRACKER")
        print("====================================")
        print("1. Add a Study Session")
        print("2. View Saved Sessions")
        print("3. Show Weekly Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Thank you for using Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()
