import json
import secrets
import string
from pathlib import Path


class Bank:

    database = "data.json"
    data = []

    # Load existing data
    @classmethod
    def __load_data(cls):

        file = Path(cls.database)

        if file.exists():
            try:
                with open(file, "r") as fs:
                    cls.data = json.load(fs)

                # Convert old integer PINs to strings
                for account in cls.data:
                    account["pin"] = str(account["pin"])

            except (json.JSONDecodeError, OSError) as err:
                print(f"Error loading database: {err}")

    # Save data
    @classmethod
    def __update(cls):

        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    # Generate account number
    @classmethod
    def __account_generate(cls):

        while True:

            alpha = [secrets.choice(string.ascii_uppercase) for _ in range(3)]

            num = [secrets.choice(string.digits) for _ in range(3)]

            spchar = secrets.choice("!@#$%^&*")

            account_id = alpha + num + [spchar]

            secrets.SystemRandom().shuffle(account_id)

            account_id = "".join(account_id)

            if not any(
                account["accountNo"] == account_id
                for account in cls.data
            ):
                return account_id

    # Find account
    @classmethod
    def __find_account(cls, account_no, pin):

        for account in cls.data:

            if (
                account["accountNo"] == account_no
                and account["pin"] == pin
            ):
                return account

        return None

    # Authenticate user
    @classmethod
    def __authenticate(cls):

        account = input("Enter your account number: ")
        pin = input("Enter your 4-digit PIN: ")

        if not pin.isdigit() or len(pin) != 4:
            print("Invalid PIN format")
            return None

        userdata = cls.__find_account(account, pin)

        if userdata is None:
            print("Account not found or incorrect PIN")
            return None

        return userdata

    # Create account
    def create_account(self):

        name = input("Enter your name: ").strip()
        age = input("Enter your age: ").strip()
        email = input("Enter your email: ").strip().lower()
        pin = input("Enter your 4-digit PIN: ").strip()

        # Validate age
        if not age.isdigit() or int(age) < 18:
            print("You must be at least 18 years old")
            return

        # Validate PIN
        if not pin.isdigit() or len(pin) != 4:
            print("PIN must contain exactly 4 digits")
            return

        # Validate email
        allowed_domains = ("gmail.com", "icloud.com", "outlook.com")

        if email.count("@") != 1:
            print("Invalid email")
            return

        domain = email.split("@")[1]

        if domain not in allowed_domains or not email.split("@")[0]:
            print("Only Gmail, iCloud and Outlook are supported")
            return

        info = {
            "name": name,
            "age": int(age),
            "email": email,
            "pin": pin,
            "accountNo": Bank.__account_generate(),
            "balance": 0
        }

        Bank.data.append(info)
        Bank.__update()

        print("\nAccount created successfully!")
        print("Your account number:", info["accountNo"])

    # Deposit money
    def deposit_money(self):

        userdata = Bank.__authenticate()

        if userdata is None:
            return

        try:
            amount = int(input("Enter deposit amount: "))

            if not 0 < amount <= 10000:
                print("Amount must be between 1 and 10000")
                return

            userdata["balance"] += amount

            Bank.__update()

            print("Amount deposited successfully!")
            print("Available balance:", userdata["balance"])

        except ValueError:
            print("Please enter a valid amount")

    # Withdraw money
    def withdraw_money(self):

        userdata = Bank.__authenticate()

        if userdata is None:
            return

        try:
            amount = int(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Amount must be greater than zero")
                return

            if amount > userdata["balance"]:
                print("Insufficient balance")
                return

            userdata["balance"] -= amount

            Bank.__update()

            print("Withdrawal successful!")
            print("Available balance:", userdata["balance"])

        except ValueError:
            print("Please enter a valid amount")

    # Show account details
    def show_details(self):

        userdata = Bank.__authenticate()

        if userdata is None:
            return

        print("\n----- ACCOUNT DETAILS -----")

        for key, value in userdata.items():

            # Never display PIN
            if key != "pin":
                print(f"{key}: {value}")

    # Update account details
    def update_details(self):

        userdata = Bank.__authenticate()

        if userdata is None:
            return

        print("\n1. Update name")
        print("2. Update email")
        print("3. Update PIN")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter new name: ").strip()

            if not name:
                print("Name cannot be empty")
                return

            userdata["name"] = name

        elif choice == "2":

            email = input("Enter new email: ").strip().lower()

            allowed_domains = ("gmail.com", "icloud.com", "outlook.com")

            if email.count("@") != 1:
                print("Invalid email")
                return

            domain = email.split("@")[1]

            if domain not in allowed_domains or not email.split("@")[0]:
                print("Unsupported email")
                return

            userdata["email"] = email

        elif choice == "3":

            pin = input("Enter new 4-digit PIN: ")

            if not pin.isdigit() or len(pin) != 4:
                print("PIN must contain exactly 4 digits")
                return

            userdata["pin"] = pin

        else:
            print("Invalid choice")
            return

        Bank.__update()

        print("Account details updated successfully!")

    # Delete account
    def delete_account(self):

        userdata = Bank.__authenticate()

        if userdata is None:
            return

        confirm = input(
            "Are you sure you want to delete your account? (y/n): "
        ).lower()

        if confirm == "y":

            Bank.data.remove(userdata)

            Bank.__update()

            print("Account deleted successfully!")

        elif confirm == "n":

            print("Account deletion cancelled")

        else:
            print("Invalid input")


# Load database
Bank._Bank__load_data()


# Main menu
def main():

    user = Bank()

    while True:

        print("\n========== BANK MANAGEMENT SYSTEM ==========")

        print("1. Create an account")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Show account details")
        print("5. Update account details")
        print("6. Delete account")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            user.create_account()

        elif choice == "2":
            user.deposit_money()

        elif choice == "3":
            user.withdraw_money()

        elif choice == "4":
            user.show_details()

        elif choice == "5":
            user.update_details()

        elif choice == "6":
            user.delete_account()

        elif choice == "7":
            print("Thank you for using our banking system!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()