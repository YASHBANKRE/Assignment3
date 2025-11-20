from user_login import register_user, login_user, forgot_password
import sys

def main_menu():
    while True:
        print("\n==== MAIN MENU ====")
        print("1. Register")
        print("2. Login")
        print("3. Forgot Password")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            forgot_password()
        elif choice == "4":
            print("Thank you for using Quiz System. Goodbye!")
            sys.exit()
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main_menu()
