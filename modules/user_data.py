import csv
import getpass
import string


def load_users(csv_path):
    """Load user records from a CSV file."""
    with open(csv_path, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_users(csv_path, users, fieldnames):
    """Save user records to a CSV file."""
    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames)
        writer.writeheader()
        writer.writerows(users)


def get_name():
    """Prompt for a first and last name."""
    while True:
        new_name = input(
            "Enter your first name and last name: "
        ).strip().title()

        if len(new_name.split()) >= 2:
            return new_name

        print("Please enter your first and last name")


def get_username(users, current_user_id=None):
    """Prompt for a username not used by another account."""
    while True:
        new_user_name = input("Enter new username: ").strip().lower()

        if not new_user_name:
            continue

        for user in users:
            if (
                new_user_name == user["Username"]
                and user["UserID"] != current_user_id
            ):
                print(
                    "Username already exists\nError; return to new user name"
                )
                break
        else:
            print("Username is available")
            return new_user_name


def get_password():
    """Prompt for a password that meets the account requirements."""
    while True:
        new_password = getpass.getpass(
            "Enter new password.\n"
            "Please make sure that the password is at least 8 characters long "
            "and does not contain any spaces.\n"
            "It must also contain at least one special character "
            "and one number: ",
            echo_char="*",
        )

        if (
            len(new_password) >= 8
            and " " not in new_password
            and any(char.isdigit() for char in new_password)
            and any(char in string.punctuation for char in new_password)
        ):
            print("The password meets the requirements.")
            return new_password

        print("Error; the password does not meet the requirements.")


def get_email(users, current_user_id=None):
    """Prompt for a valid, unused email address."""
    while True:
        new_email = input("Enter your E-Mail: ").strip().lower()

        if (
            new_email.count("@") != 1
            or not new_email.split("@")[0]
            or "." not in new_email.split("@")[1]
            or " " in new_email
        ):
            print("Invalid email address. Please try again.")
            continue

        for user in users:
            if (
                new_email == user["Email"]
                and user["UserID"] != current_user_id
            ):
                print("Email already exists\nError; return to new email")
                break

        else:
            print("Email is available")
            return new_email


def update_user(csv_path, fieldnames, user, field, new_value):
    """Update a user's field and save all records to the CSV file."""
    users = load_users(csv_path)

    for account in users:
        if account["UserID"] == user["UserID"]:
            account[field] = new_value
            user[field] = new_value
            save_users(csv_path, users, fieldnames)
            return


def get_payment_options():
    """Prompt the user to select an accepted payment option."""
    print("Choose your payment option.\n TWINT\n Bank Card")

    while True:
        payment_option = input(
            "Enter your payment option: "
        ).strip().upper()

        if payment_option in ("TWINT", "BANK CARD"):
            return payment_option

        print("Error; return to payment option")
