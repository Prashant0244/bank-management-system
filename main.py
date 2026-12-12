import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():
            with open(database, 'r') as fs:
                    data = json.loads(fs.read())
        else:
             print('no such file exist')

    except Exception as err:
         print(f'an exception occurred as {err}')

    def create_account(self):
        pass

print('Press 1 for creating an account')
print('Press 2 for depositing the money')
print('Press 3 for withdrawing the money')
print('Press 4 for account details')
print('Press 5 for updating account details')
print('Press 6 for deleting your account')

check = int(input('tell your response:- '))

user = Bank()

if check == 1:
    user.create_account