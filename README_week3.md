# Week 3: Data Structures & Record Manager

## Overview
This task covers practical usage of core Python data structures (**list**, **tuple**, **dictionary**, and **set**) and implements a **Record Manager** in `week3.py` with input validation and menu-driven actions.

## Why Each Data Structure Was Chosen
- **Dictionary (`dict`):** Used as the main store for student records (`student_id -> record details`) because fast key-based lookup, insertion, and updates are natural when each record has a unique ID.
- **List (`list`):** Used for ordered sequences such as `topics_covered` and `activity_log` where item order matters and elements are added sequentially.
- **Tuple (`tuple`):** Used for fixed/read-only groupings like `(track, "Remote")` and program metadata where immutability helps prevent accidental changes.
- **Set (`set`):** Used for `unique_tracks` and `submitted_weeks` to automatically keep unique values without duplicates.

## How to Run
```bash
python3 week3.py

Authon
MD Robiul Islam Nahiyan

=== NextByte Studio - Week 3 Data Structures & Record Manager ===

--- 1. Practical Examples of Core Data Structures ---
Topics (List): ['Variables', 'Loops', 'Functions', 'Data Structures']
Program Info (Tuple): ('NextByte Studio', 'Python Internship', 8)
Student Scores (Dictionary): {'STU-101': 88, 'STU-102': 92, 'STU-103': 79, 'STU-104': 95}
Unique Submitted Weeks (Set): {1, 2, 3}
Saved record for Amina Rahman [S01].
Saved record for Tariq Hasan [S02].

Choose an option:
1. Add Student Record
2. View All Records
3. Search Record by ID
4. Show Summary
5. Exit
Enter choice (1-5): 1
Enter Student ID (e.g., S03): 12
Enter Student Name: nahiyan
Enter Track (e.g., Python Backend): backend engineer
Enter Score (0-100): 20
Saved record for nahiyan [12].

Choose an option:
1. Add Student Record
2. View All Records
3. Search Record by ID
4. Show Summary
5. Exit
Enter choice (1-5): 5
Exiting Week 3 Record Manager. Goodbye!
