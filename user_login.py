import random
from datetime import datetime
from admin import admin_menu

USERS_FILE = "users.txt"
RESULTS_FILE = "results.txt"
QUESTIONS_FILE = "questions.txt"

# REGISTER -->
def register_user():
    print("\n==== REGISTER NEW USER ====")
    name = input("Full Name: ")
    email = input("Email: ")
    username = input("Username: ")
    password = input("Password: ")
    college = input("College Name: ")
    branch = input("Branch: ")
    gender = input("Gender: ")
    passing_year = input("Passing Year: ")
    contact_name = input("Emergency Contact Name: ")
    contact_number = input("Emergency Contact Number: ")

    with open(USERS_FILE, "a") as f:
        f.write(f"{username},{password},{name},{email},user,{college},{branch},{gender},{passing_year},{contact_name},{contact_number}\n")

    print("Registration Successful! You can now login.")

# LOGIN -->
def login_user():
    print("\n==== LOGIN ====")
    username = input("Username: ")
    password = input("Password: ")

    with open(USERS_FILE, "r") as f:
        users = [line.strip().split(",") for line in f.readlines()]

    for user in users:
        if len(user) >= 5 and user[0] == username and user[1] == password:
            role = user[4]
            print(f"\n Login successful! Welcome {user[2]}")

            if role == "admin":
                admin_menu()
            else:
                user_menu(username, user)
            return

    print("Invalid username or password!")

# FORGOT PASSWORD -->
def forgot_password():
    print("\n==== FORGOT PASSWORD ====")
    username = input("Enter your username: ")
    new_password = input("Enter new password: ")

    with open(USERS_FILE, "r") as f:
        lines = f.readlines()

    updated = False
    with open(USERS_FILE, "w") as f:
        for line in lines:
            data = line.strip().split(",")
            if data[0] == username:
                data[1] = new_password
                updated = True
            f.write(",".join(data) + "\n")

    if updated:
        print(" Password updated successfully!")
    else:
        print(" Username not found.")

# USER MENU -->
def user_menu(username, user):
    while True:
        print(f"\n==== USER MENU ({username}) ====")
        print("1. Attempt Quiz")
        print("2. View Result")
        print("3. Show Profile")
        print("4. Update Profile")
        print("5. Change Password")
        print("6. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            select_section(username)
        elif choice == "2":
            view_result(username)
        elif choice == "3":
            show_profile(user)
        elif choice == "4":
            update_profile(username)
        elif choice == "5":
            forgot_password()
        elif choice == "6":
            print("Logged out successfully!")
            break
        else:
            print(" Invalid choice.")

#  SECTION SELECTOR -->
def select_section(username):
    print("\n==== SELECT QUIZ SECTION ====")
    print("1. DBMS")
    print("2. DSA")
    print("3. Python")
    choice = input("Enter choice: ")

    if choice == "1":
        attempt_quiz(username, "DBMS")
    elif choice == "2":
        attempt_quiz(username, "DSA")
    elif choice == "3":
        attempt_quiz(username, "Python")
    else:
        print(" Invalid choice.")

#ATTEMPT QUIZ -->
def attempt_quiz(username, section):
    print(f"\n==== {section} QUIZ ====")
    print("All questions are compulsory.\n")

    with open(QUESTIONS_FILE, "r") as f:
        questions = [line.strip().split("|") for line in f.readlines() if line.strip().startswith(section + ":")]

    if not questions:
        print(" No questions found for this section.")
        return

    random.shuffle(questions)
    score = 0
    total = len(questions)

    for i, q in enumerate(questions, start=1):
        question = q[0].split(":", 1)[1]
        print(f"\nQ{i}: {question}")
        print(f"a) {q[1]}\nb) {q[2]}\nc) {q[3]}\nd) {q[4]}")
        ans = input("Your answer (a/b/c/d): ").lower()
        if ans == q[5].lower():
            score += 1

    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(RESULTS_FILE, "a") as f:
        f.write(f"{username},{section},{score},{total},{date_time}\n")

    print(f"\n Quiz completed! Your score: {score}/{total}")

#VIEW RESULT -->
def view_result(username):
    found = False
    with open(RESULTS_FILE, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == username:
                print(f"Section: {data[1]} | Score: {data[2]}/{data[3]} | Date: {data[4]}")
                found = True
    if not found:
        print(" No results found.")

# SHOW PROFILE -->
def show_profile(user):
    print("\n==== YOUR PROFILE ====")
    fields = ["Username", "Password", "Full Name", "Email", "Role", "College", "Branch", "Gender", "Passing Year", "Contact Name", "Contact Number"]
    for i in range(len(fields)):
        print(f"{fields[i]}: {user[i]}")

#  UPDATE PROFILE -->
def update_profile(username):
    with open(USERS_FILE, "r") as f:
        lines = f.readlines()

    new_lines = []
    updated = False
    for line in lines:
        data = line.strip().split(",")
        if data[0] == username:
            print("\n==== UPDATE PROFILE ====")
            data[2] = input("New Name: ")
            data[3] = input("New Email: ")
            data[5] = input("New College: ")
            data[6] = input("New Branch: ")
            data[7] = input("New Gender: ")
            data[8] = input("New Passing Year: ")
            data[9] = input("New Contact Name: ")
            data[10] = input("New Contact Number: ")
            updated = True
        new_lines.append(",".join(data) + "\n")

    with open(USERS_FILE, "w") as f:
        f.writelines(new_lines)

    if updated:
        print(" Profile updated successfully!")
    else:
        print(" Username not found.")
