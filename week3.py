# Week 3: Data Structures & Record Manager


def demonstrate_data_structures():
    """Demonstrate practical examples of list, tuple, dictionary, and set."""
    print("\n--- 1. Practical Examples of Core Data Structures ---")

    # List: ordered, mutable collection (good for dynamic items like task queues or tags)
    topics_covered = ["Variables", "Loops", "Functions"]
    topics_covered.append("Data Structures")
    print("Topics (List):", topics_covered)

    # Tuple: ordered, immutable collection (good for fixed records like coordinates or config)
    internship_meta = ("NextByte Studio", "Python Internship", 8)
    print("Program Info (Tuple):", internship_meta)

    # Dictionary: key-value mapping (good for fast lookup by unique ID/key)
    student_scores = {
        "STU-101": 88,
        "STU-102": 92,
        "STU-103": 79,
    }
    student_scores["STU-104"] = 95
    print("Student Scores (Dictionary):", student_scores)

    # Set: unordered collection of unique elements (good for deduplication & membership checks)
    submitted_weeks = {1, 2, 2, 3}
    submitted_weeks.add(3)
    print("Unique Submitted Weeks (Set):", submitted_weeks)


class RecordManager:
    """Small record manager using dictionary for records, list for ordered history,
    tuple for immutable course tag, and set for unique active tracks."""

    def __init__(self):
        # Key: student_id -> Value: dict with details
        self.records = {}
        # Track insertion/activity order
        self.activity_log = []
        # Track unique skills/tracks
        self.unique_tracks = set()

    def add_student(self, student_id, name, track, score):
        if student_id in self.records:
            print(f"Record with ID '{student_id}' already exists. Updating instead.")

        # Immutable course/track summary tuple
        program_tag = (track, "Remote")
        self.records[student_id] = {
            "name": name,
            "track": program_tag,
            "score": score,
        }
        self.unique_tracks.add(track)
        self.activity_log.append(f"Added/Updated {student_id} ({name})")
        print(f"Saved record for {name} [{student_id}].")

    def view_records(self):
        print("\n--- Stored Student Records ---")
        if not self.records:
            print("No records found.")
            return

        for sid, info in self.records.items():
            track_name, mode = info["track"]
            print(
                f"ID: {sid} | Name: {info['name']} | "
                f"Track: {track_name} ({mode}) | Score: {info['score']}"
            )

    def search_record(self, student_id):
        record = self.records.get(student_id)
        if record:
            track_name, mode = record["track"]
            print(
                f"Found -> ID: {student_id}, Name: {record['name']}, "
                f"Track: {track_name} ({mode}), Score: {record['score']}"
            )
        else:
            print(f"No record found for ID '{student_id}'.")

    def show_summary(self):
        print("\n--- Summary ---")
        print("Total Records:", len(self.records))
        print("Unique Tracks (Set):", sorted(self.unique_tracks))
        print("Recent Activity (List):", self.activity_log[-5:])


def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_valid_score(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            score = float(raw)
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Invalid number! Please enter a valid score.")


def main():
    print("=== NextByte Studio - Week 3 Data Structures & Record Manager ===")
    demonstrate_data_structures()

    manager = RecordManager()
    # Preload two sample records so demo runs smoothly
    manager.add_student("S01", "Amina Rahman", "Python Backend", 91.5)
    manager.add_student("S02", "Tariq Hasan", "Django API", 85.0)

    while True:
        print("\nChoose an option:")
        print("1. Add Student Record")
        print("2. View All Records")
        print("3. Search Record by ID")
        print("4. Show Summary")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()
        if choice == "1":
            sid = get_non_empty_input("Enter Student ID (e.g., S03): ").upper()
            name = get_non_empty_input("Enter Student Name: ")
            track = get_non_empty_input("Enter Track (e.g., Python Backend): ")
            score = get_valid_score("Enter Score (0-100): ")
            manager.add_student(sid, name, track, score)
        elif choice == "2":
            manager.view_records()
        elif choice == "3":
            sid = get_non_empty_input("Enter Student ID to search: ").upper()
            manager.search_record(sid)
        elif choice == "4":
            manager.show_summary()
        elif choice == "5":
            print("Exiting Week 3 Record Manager. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a number from 1 to 5.")


if __name__ == "__main__":
    main()