import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    try:
        if Path(database).exists():
            with open(database, "r") as fs:
                data = json.loads(fs.read())
        else:
            print("no such file exist")

    except Exception as err:
        print(f"an exception occurred as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            fs.write(json.dumps(cls.data))

    @classmethod
    def __account_generate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*", k=1)
        id = alpha + num + spchar
        random.shuffle(id)
        return "".join(id)

    def create_account(self):
        info = {
            "name": input("tell your name:- "),
            "age": int(input("tell your age:- ")),
            "email": input("tell your email:- "),
            "pin": int(input("tell your 4 digit pin:- ")),
            "accountNo": Bank.__account_generate(),
            "balance": 0,
        }

        if info["age"] < 18 or len(str(info["pin"])) != 4:
            print("you can not create an account")
        elif "@" not in info["email"] or "." not in info["email"]:
            print("Invalid email")
        elif not info["email"].endswith(("gmail.com", "icloud.com", "outlook.com")):
            print("only gmail, icloud and outlook are supported.")
        else:
            for category, detail in info.items():
                print(f"{category}: {detail}")
            print(f'please note your account number:- {info["accountNo"]}')

            Bank.data.append(info)

            Bank.__update()

    def deposit_money(self):
        account = input("tell your account number:- ")
        pin = int(input("tell your 4 digit pin:- "))

        userdata = [i for i in Bank.data if i['accountNo'] == account and i['pin'] == pin]

        if not userdata:
            print('account data not found')
        else:
            amount = int(input('how much you want to deposit:- '))
            if amount >= 10000 or amount < 0:
                print('amount should be between 0 to 10000')
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print('amount deposited successfully')

    def withdraw_money(self):
        account = input('please enter your account number:- ')
        pin = int(input('please enter your pin:- '))

        userdata = [i for i in Bank.data if i['accountNo'] == account and i['pin'] == pin]
        
        if not userdata:
            print('sorry account data not found')
        else:
          print('your current available balance is', userdata[0]['balance'])
          withdraw = int(input('how much you want to withdraw:- '))

          if withdraw > userdata[0]['balance']:
               print('entered amount is greater than available balance')
          else:
               userdata[0]['balance'] -= withdraw
               Bank.__update()
               print(f'withdraw successful and available balance is {userdata[0]['balance']}')

    def show_details(self):
        account = input('please enter your account number:- ')
        pin = int(input('please enter your pin:- '))

        userdata = [i for i in Bank.data if i['accountNo'] == account and i['pin'] == pin]

        if not userdata:
         print('sorry account data not found')
        else:
          #   print(userdata[0])
            for key, values in userdata[0].items():
                print(key,':', values)
                
    def update_details(self):
        account = input('please enter your account number:- ')
        pin = int(input('please enter your pin:- '))

        userdata = [i for i in Bank.data if i['accountNo'] == account and i['pin'] == pin]
        
        if not userdata:
            print('sorry account data not found')
        else:
            print('press 1 to update name')
            print('press 2 to update email')
            print('press 3 to update pin')

            check = int(input('tell your response:- '))

            if check == 1:
                userdata[0]['name'] = input('new name:- ')
                user.__update()
                print('your name updated')
            elif check == 2:
                userdata[0]['email'] = input('new email:- ')
                user.__update()
                print('your email updated')
            elif check == 3:
                userdata[0]['pin'] = int(input('new pin:- '))
                user.__update()
                print('your pin updated')
            else:
                print('invalid response')

    def delete_account(self):
        account = input('please enter your account number:- ')
        pin = int(input('please enter your pin:- '))

        userdata = [i for i in Bank.data if i['accountNo'] == account and i['pin'] == pin]

        if not userdata:
            print('account not found')
        else:
            check = input('press y to processed or press n to exit:- ')

            if check == 'n' or check == 'N':
                print('you cancelled it')
            elif check == 'y' or check == 'Y':
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                Bank.__update()
                print('account successfully deleted')
            else:
                print('invalid input')

print("Press 1 for creating an account")
print("Press 2 for depositing the money")
print("Press 3 for withdrawing the money")
print("Press 4 for account details")
print("Press 5 for updating account details")
print("Press 6 for deleting your account")

check = int(input("tell your response:- "))

user = Bank()

if check == 1:
    user.create_account()
elif check == 2:
    user.deposit_money()
elif check == 3:
    user.withdraw_money()
elif check == 4:
    user.show_details()
elif check == 5:
    user.update_details()
elif check == 6:
    user.delete_account()