QUESTIONS_FILE = "questions.txt"
USERS_FILE = "users.txt"
RESULTS_FILE = "results.txt"

def admin_menu():
    while True:
        print("\n==== ADMIN MENU ====")
        print("1. Add Question")
        print("2. View All Questions")
        print("3. Delete Question")
        print("4. View All Users")
        print("5. View All Results")
        print("6. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            add_question()
        elif choice == "2":
            view_all_questions()
        elif choice == "3":
            delete_question()
        elif choice == "4":
            view_all_users()
        elif choice == "5":
            view_all_results()
        elif choice == "6":
            print("Logging out...")
            break
        else:
            print(" Invalid choice.")

def add_question():
    print("\n==== ADD QUESTION ====")
    section = input("Enter section (DBMS/DSA/Python): ").upper()
    question = input("Question: ")
    a = input("Option a: ")
    b = input("Option b: ")
    c = input("Option c: ")
    d = input("Option d: ")
    ans = input("Correct answer (a/b/c/d): ").lower()

    with open(QUESTIONS_FILE, "a") as f:
        f.write(f"{section}:{question}|{a}|{b}|{c}|{d}|{ans}\n")

    print(" Question added successfully!")

def view_all_questions():
    print("\n==== ALL QUESTIONS ====")
    with open(QUESTIONS_FILE, "r") as f:
        for i, line in enumerate(f.readlines(), start=1):
            print(f"{i}. {line.strip()}")

def delete_question():
    view_all_questions()
    q_no = int(input("Enter question number to delete: "))
    with open(QUESTIONS_FILE, "r") as f:
        lines = f.readlines()
    if 1 <= q_no <= len(lines):
        del lines[q_no - 1]
        with open(QUESTIONS_FILE, "w") as f:
            f.writelines(lines)
        print(" Question deleted.")
    else:
        print(" Invalid question number.")

def view_all_users():
    print("\n==== ALL USERS ====")
    with open(USERS_FILE, "r") as f:
        for line in f:
            u = line.strip().split(",")
            print(f"{u[0]} - {u[2]} ({u[4]}) - {u[5]} - {u[6]}")

def view_all_results():
    print("\n==== ALL RESULTS ====")
    with open(RESULTS_FILE, "r") as f:
        for line in f:
            r = line.strip().split(",")
            print(f"User: {r[0]}, Section: {r[1]}, Score: {r[2]}/{r[3]}, Date: {r[4]}")
