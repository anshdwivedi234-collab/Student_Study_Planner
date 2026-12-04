# Student Study Planner
# 1st Semester Python Project (2026CSAE100)
# [E1] Python Installation, IDEs and First Program: Standalone Python script runnable in VS Code / Google Colab

import datetime

# Main dictionary to store all subjects, chapters, and projects/assignments
subjects = {}


# [E7] Introduction to Functions: User-defined function with parameter and return value
def get_days_left(date_str):
    parts = date_str.split("-")  # [E4] Built-in string method: split()
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    target_date = datetime.date(year, month, day)
    today = datetime.date.today()
    return (target_date - today).days  # [E2] Arithmetic operator (-)


# [E7] Modular function: 1. Add a new subject
def add_subject():
    print("\n--- Add Subject ---")
    name = input("Enter subject name: ").strip().title()  # [E4] String methods: strip() and title()

    if name == "":
        print("Subject name cannot be empty.")
        return

    # [E6] Membership operator (in) to avoid duplicate subjects
    if name in subjects:
        print("This subject is already added.")
        return

    date_str = input("Enter exam date (DD-MM-YYYY): ").strip()
    parts = date_str.split("-")  # [E4] String method: split()
    # [E2] Comparison & logical operators (!=, or, not, and) + [E4] isdigit()
    if len(parts) != 3 or not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        print("Wrong date format! Please use DD-MM-YYYY (example: 15-12-2026).")
        return

    days_left = get_days_left(date_str)
    # [E3] Nested data structure: lists ("chapters", "tasks") inside a dictionary
    subjects[name] = {
        "exam_date": date_str,
        "days_left": days_left,
        "chapters": [],
        "tasks": []
    }
    print(f"Subject '{name}' added! ({days_left} days left for exam)")


# [E7] Modular function: 2. Add a chapter to a subject
def add_chapter():
    print("\n--- Add Chapter ---")
    if len(subjects) == 0:
        print("No subjects added yet. Add a subject first.")
        return

    subject_names = list(subjects.keys())  # [E3] List creation from dictionary keys
    for i in range(len(subject_names)):
        print(f"{i + 1}. {subject_names[i]}")

    choice = input("Choose subject number: ").strip()
    if not choice.isdigit():  # [E4] String method: isdigit()
        print("Please enter a valid number.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(subject_names):  # [E2] Comparison & logical operators (<, or, >=)
        print("Invalid subject number.")
        return

    sub_name = subject_names[index]  # [E3] List indexing
    ch_name = input("Enter chapter name: ").strip().title()
    if ch_name == "":
        print("Chapter name cannot be empty.")
        return

    importance = input("Enter importance (High / Medium / Low): ").strip().title()
    if importance != "High" and importance != "Medium" and importance != "Low":  # [E2] Logical 'and'
        print("Invalid importance! Setting it to Medium.")
        importance = "Medium"

    hours_input = input("Estimated study hours (e.g., 2 or 1.5): ").strip()
    # [E4] String methods: replace() and isdigit() for decimal validation
    if not hours_input.replace(".", "", 1).isdigit():
        print("Invalid hours entered.")
        return

    hours = float(hours_input)

    chapter = {
        "name": ch_name,
        "importance": importance,
        "hours": hours,
        "status": "Pending"
    }
    subjects[sub_name]["chapters"].append(chapter)  # [E3] List append()
    print(f"Chapter '{ch_name}' added to {sub_name}.")


# [E7] Modular function: 3. Add a subject-wise project or assignment
def add_project_or_assignment():
    print("\n--- Add Project / Assignment ---")
    if len(subjects) == 0:
        print("No subjects added yet. Add a subject first.")
        return

    subject_names = list(subjects.keys())  # [E3] List of subject names
    for i in range(len(subject_names)):
        print(f"{i + 1}. {subject_names[i]}")

    choice = input("Choose subject number: ").strip()
    if not choice.isdigit():
        print("Please enter a valid number.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(subject_names):
        print("Invalid subject number.")
        return

    sub_name = subject_names[index]
    task_type = input("Type (Project / Assignment): ").strip().title()
    if task_type != "Project" and task_type != "Assignment":
        print("Invalid type! Setting it to Assignment.")
        task_type = "Assignment"

    title = input(f"Enter {task_type.lower()} title: ").strip().title()  # [E4] String method: lower()
    if title == "":
        print("Title cannot be empty.")
        return

    due_date = input("Enter due date (DD-MM-YYYY): ").strip()
    parts = due_date.split("-")
    if len(parts) != 3 or not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        print("Wrong date format! Please use DD-MM-YYYY.")
        return

    task = {
        "type": task_type,
        "title": title,
        "due_date": due_date,
        "status": "Pending"
    }
    subjects[sub_name]["tasks"].append(task)  # [E3] List append() for subject-wise tasks
    print(f"{task_type} '{title}' added to {sub_name}.")


# [E7] Modular function: 4. View all subjects, chapters, and projects/assignments
def view_all():
    print("\n--- All Subjects, Chapters & Tasks ---")
    if len(subjects) == 0:
        print("No subjects added yet.")
        return

    for sub_name in subjects:
        info = subjects[sub_name]
        print(f"\nSubject: {sub_name} | Exam Date: {info['exam_date']} ({info['days_left']} days left)")

        chapters = info["chapters"]  # [E3] Accessing nested chapters list
        print("  Chapters:")
        if len(chapters) == 0:
            print("    No chapters added.")
        else:
            for i in range(len(chapters)):
                ch = chapters[i]
                print(f"    {i + 1}. {ch['name']} - {ch['importance']} - {ch['hours']} hrs - [{ch['status']}]")

        tasks = info["tasks"]  # [E3] Accessing nested tasks list
        print("  Projects & Assignments:")
        if len(tasks) == 0:
            print("    No projects or assignments added.")
        else:
            for i in range(len(tasks)):
                t = tasks[i]
                print(f"    {i + 1}. [{t['type']}] {t['title']} | Due: {t['due_date']} | [{t['status']}]")


# [E7] Modular function: 5. Mark a chapter or project/assignment as Completed or Pending
def update_status():
    print("\n--- Update Status ---")
    if len(subjects) == 0:
        print("No subjects added yet.")
        return

    subject_names = list(subjects.keys())
    for i in range(len(subject_names)):
        print(f"{i + 1}. {subject_names[i]}")

    sub_choice = input("Choose subject number: ").strip()
    if not sub_choice.isdigit():
        print("Invalid input.")
        return

    sub_index = int(sub_choice) - 1
    if sub_index < 0 or sub_index >= len(subject_names):
        print("Invalid subject number.")
        return

    sub_name = subject_names[sub_index]
    print("What do you want to update?")
    print("1. Chapter")
    print("2. Project / Assignment")
    item_type = input("Enter choice (1 or 2): ").strip()

    if item_type == "1":
        items = subjects[sub_name]["chapters"]
        if len(items) == 0:
            print("No chapters in this subject.")
            return
        for i in range(len(items)):
            print(f"{i + 1}. {items[i]['name']} [{items[i]['status']}]")
    elif item_type == "2":
        items = subjects[sub_name]["tasks"]
        if len(items) == 0:
            print("No projects or assignments in this subject.")
            return
        for i in range(len(items)):
            print(f"{i + 1}. [{items[i]['type']}] {items[i]['title']} [{items[i]['status']}]")
    else:
        print("Invalid choice.")
        return

    item_choice = input("Choose item number: ").strip()
    if not item_choice.isdigit():
        print("Invalid input.")
        return

    item_index = int(item_choice) - 1
    if item_index < 0 or item_index >= len(items):
        print("Invalid number.")
        return

    if items[item_index]["status"] == "Pending":
        items[item_index]["status"] = "Completed"
    else:
        items[item_index]["status"] = "Pending"

    print(f"Status updated to [{items[item_index]['status']}]!")


# [E7] Helper function with parameters & return value to calculate priority score
def get_priority(importance, days_left):
    if importance == "High":
        points = 3
    elif importance == "Medium":
        points = 2
    else:
        points = 1

    # [E2] Comparison operators (<=) for exam urgency
    if days_left <= 3:
        urgency = 5
    elif days_left <= 7:
        urgency = 3
    else:
        urgency = 1

    return points * 2 + urgency  # [E2] Arithmetic expression (* and +)


# [E7] Modular function: 6. Generate prioritized study schedule
def make_schedule():
    print("\n--- Study Schedule ---")
    if len(subjects) == 0:
        print("No subjects added yet.")
        return

    pending_list = []  # [E3] List to collect all pending chapter dictionaries
    for sub_name in subjects:
        days_left = subjects[sub_name]["days_left"]
        for ch in subjects[sub_name]["chapters"]:
            if ch["status"] == "Pending":
                score = get_priority(ch["importance"], days_left)  # [E7] Function invocation
                pending_list.append({
                    "subject": sub_name,
                    "chapter": ch["name"],
                    "importance": ch["importance"],
                    "hours": ch["hours"],
                    "days_left": days_left,
                    "score": score
                })

    if len(pending_list) == 0:
        print("All chapters are already completed!")
        return

    daily_input = input("How many hours can you study per day? ").strip()
    # [E4] String validation + [E2] logical & comparison operators
    if not daily_input.replace(".", "", 1).isdigit() or float(daily_input) <= 0:
        print("Please enter a valid positive number of hours.")
        return

    daily_hours = float(daily_input)

    # [E8] Lambda function used as sort key to order highest priority chapters first
    pending_list.sort(key=lambda x: x["score"], reverse=True)

    day = 1
    hours_left_today = daily_hours
    print(f"\nYour Study Plan ({daily_hours} hrs/day):")
    print(f"\nDay {day}:")

    for task in pending_list:
        needed = task["hours"]
        while needed > 0:
            if hours_left_today == 0:
                day = day + 1
                hours_left_today = daily_hours
                print(f"\nDay {day}:")

            if needed <= hours_left_today:
                study_now = needed
            else:
                study_now = hours_left_today

            print(f"  - {task['subject']}: {task['chapter']} ({study_now} hrs, {task['importance']} Priority)")
            needed = round(needed - study_now, 2)  # [E2] Arithmetic operator (-)
            hours_left_today = round(hours_left_today - study_now, 2)


# [E7] Modular function: 7. View study progress summary
def view_progress():
    print("\n--- Study Progress ---")
    if len(subjects) == 0:
        print("No subjects added yet.")
        return

    total_chapters = 0
    completed_chapters = 0
    total_tasks = 0
    completed_tasks = 0
    pending_hours = 0

    for sub_name in subjects:
        chapters = subjects[sub_name]["chapters"]
        tasks = subjects[sub_name]["tasks"]

        sub_total = len(chapters)
        sub_done = 0
        for ch in chapters:
            if ch["status"] == "Completed":
                sub_done = sub_done + 1
            else:
                pending_hours = pending_hours + ch["hours"]

        task_total = len(tasks)
        task_done = 0
        for t in tasks:
            if t["status"] == "Completed":
                task_done = task_done + 1

        total_chapters = total_chapters + sub_total
        completed_chapters = completed_chapters + sub_done
        total_tasks = total_tasks + task_total
        completed_tasks = completed_tasks + task_done

        print(f"{sub_name}: {sub_done}/{sub_total} chapters | {task_done}/{task_total} projects/assignments done")

    if total_chapters > 0:
        percent = (completed_chapters / total_chapters) * 100  # [E2] Arithmetic operators (/ and *)
        print(f"\nOverall Chapter Progress: {completed_chapters}/{total_chapters} ({percent:.1f}%)")
        print(f"Total Pending Study Hours: {pending_hours} hrs")
    else:
        print("\nNo chapters added yet.")

    if total_tasks > 0:
        print(f"Projects & Assignments  : {completed_tasks}/{total_tasks} completed")


# [E7] Modular function: 8. Load sample data for quick demo
def load_sample_data():
    # [E3] Pre-populated nested lists inside subject dictionaries
    subjects["Python"] = {
        "exam_date": "03-12-2026",
        "days_left": get_days_left("03-12-2026"),
        "chapters": [
            {"name": "Loops And Strings", "importance": "High", "hours": 2.0, "status": "Completed"},
            {"name": "Dictionaries", "importance": "High", "hours": 2.5, "status": "Pending"},
            {"name": "Functions", "importance": "High", "hours": 3.0, "status": "Pending"}
        ],
        "tasks": [
            {"type": "Project", "title": "Student Study Planner", "due_date": "30-11-2026", "status": "Pending"},
            {"type": "Assignment", "title": "Functions Practice Sheet", "due_date": "01-12-2026", "status": "Completed"}
        ]
    }
    subjects["Calculus"] = {
        "exam_date": "06-12-2026",
        "days_left": get_days_left("06-12-2026"),
        "chapters": [
            {"name": "Limits", "importance": "Medium", "hours": 2.0, "status": "Completed"},
            {"name": "Derivatives", "importance": "High", "hours": 3.0, "status": "Pending"}
        ],
        "tasks": [
            {"type": "Assignment", "title": "Tutorial Sheet 5", "due_date": "04-12-2026", "status": "Pending"}
        ]
    }
    subjects["EVS"] = {
        "exam_date": "10-12-2026",
        "days_left": get_days_left("10-12-2026"),
        "chapters": [
            {"name": "Ecosystems", "importance": "Low", "hours": 1.5, "status": "Pending"}
        ],
        "tasks": [
            {"type": "Project", "title": "Campus Sustainability Audit", "due_date": "08-12-2026", "status": "Pending"}
        ]
    }
    print("\nSample data loaded!")


# Main Menu Loop
while True:
    print("\n==================================")
    print("      STUDENT STUDY PLANNER")
    print("==================================")
    print("1. Add Subject")
    print("2. Add Chapter")
    print("3. Add Project / Assignment")
    print("4. View Subjects, Chapters & Tasks")
    print("5. Update Status (Chapter / Task)")
    print("6. Make Study Schedule")
    print("7. View Progress")
    print("8. Load Sample Data")
    print("9. Exit")

    choice = input("Enter choice (1-9): ").strip()  # [E4] String method: strip()

    if choice == "1":
        add_subject()
    elif choice == "2":
        add_chapter()
    elif choice == "3":
        add_project_or_assignment()
    elif choice == "4":
        view_all()
    elif choice == "5":
        update_status()
    elif choice == "6":
        make_schedule()
    elif choice == "7":
        view_progress()
    elif choice == "8":
        load_sample_data()
    elif choice == "9":
        print("Goodbye! Study well for your exams.")
        break  # [E5] Loop control statement: break to exit the while loop
    else:
        print("Invalid choice. Please enter 1 to 9.")