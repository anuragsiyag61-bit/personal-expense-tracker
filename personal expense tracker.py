import csv

import json
import hashlib
import hmac
from pathlib import Path
from getpass import getpass

user_file = Path("user.json")

# Create users only when the file doesn't exist
default_users = {
    "anurag": "123"
    }

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


if not user_file.exists():
    hashed_users = {
        username: hash_password(password)
        for username, password in default_users.items()
    }

    with user_file.open("w", encoding="utf-8") as file:
        json.dump(hashed_users, file, indent=4)


with user_file.open("r", encoding="utf-8") as file:
    users = json.load(file)



attempts = 3
logged_in = False

while attempts > 0:

    username = input("Enter username: ").strip().lower()
    password = getpass("Enter password: ")

    if username in users and hmac.compare_digest(
        users[username], hash_password(password)
    ):
        print("\nLogin successful! Welcome,", username)
        logged_in = True
        break

    attempts -= 1

    if attempts > 0:
        print(f"Incorrect username or password. {attempts} attempts left.")
    else:
        print("Account access denied. Too many attempts!")


if not logged_in:
    raise SystemExit

print("You can now access your expense tracker.")

from datetime import datetime
date = datetime.now().date()
print(date)


        


    





def search_expense():
    choice= input("do you want search amount with using(ID/CATEGORY) or no? ").strip()
    if choice =="ID":
        ID = input("enter your id")
        with open("tracker.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            expenses = list(reader)
            
            for row in expenses:
                if len(row) < 5:
                    continue
                if row[0] == ID:
                    print(row[4])
    elif choice == "CATEGORY":
        CATEGORY = input("Enter your CATEGORY: ")

        with open("tracker.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["CATEGORY"] == CATEGORY:
                    print(row["AMOUNT"])
    else:
        print("===========================================")




def add_expense():
    
    print("=============================================")

    choice = input("what do you want add expense(yes/no) ")
    if choice =="yes":
        ID = input("enter id: ")
        if Path("tracker.csv").exists():
            with open("tracker.csv" , "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if ID == row["ID"]:
                        print("ID already exits please select another ID")
                        return

        date = datetime.now().date()
        
        CATEGORY=input("enter category: ")
        DESCRIPTION=input("enter description: ")
        try:
            AMOUNT= float(input("enter amount: "))

            if AMOUNT<=0:
                print("please enter positive number for AMOUNT!")
                return
        except ValueError:
            print("please enter a valid number!")
            return

        with open("tracker.csv", "a") as file:
            writer=csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["ID","DATE","CATEGORY","DESCRIPTION","AMOUNT"])
            writer.writerow([ID, date, CATEGORY, DESCRIPTION, AMOUNT])
    if choice == "no":
        return
def view_expense():
    choice= input("do you wnat to see you expense list(yes/no)")        
    if choice == "yes":
        with open("tracker.csv", "r", newline = "") as file:
            reader = csv.DictReader(file)
            for row in reader:
                print(row)
    if choice =="no":
        return

print("======================================")
def update_expense():

    update = input("Do you want to update? (yes/no): ")

    if update == "yes":
        with open("tracker.csv", "r") as file:
            reader = csv.DictReader(file)
            expenses = list(reader)
        while True:
            option=input("do you finish your upadteor not(finish/no)  ")
            if option =="finish":
                break
            elif option == "no":

                ID = input("Enter an ID: ")
                

                for expense in expenses:
                    if expense["ID"] == ID:
                        


                        if input("Update category? (yes/no): ") == "yes":
                            expense["CATEGORY"] = input("Enter new category: ")

                        if input("Update description? (yes/no): ") == "yes":
                            expense["DESCRIPTION"] = input("Enter new description: ")

                        if input("Update amount? (yes/no): ") == "yes":
                            expense["AMOUNT"] = input("Enter new amount: ")
                        
                        with open("tracker.csv", "w", newline="") as file:
                            writer = csv.DictWriter(file, fieldnames=["ID", "DATE", "CATEGORY", "DESCRIPTION", "AMOUNT"])
                            writer.writeheader()
                            writer.writerows(expenses)
                    
            else:
                print("please enter finish or no")
                
    elif update == "no":
        print("ok")
    

        




def delete_expense():
    choice = input("do you want to delete any expense(yes/no)?🤔 ")
    if choice =="yes":
        ID = input("enter your id which row do you want to delete")
        with open("tracker.csv", "r") as file:
            reader = csv.DictReader(file)

            expenses = list(reader)
            
        with open("tracker.csv", "w") as file:
            writer = csv.DictWriter(file, fieldnames=["ID", "DATE", "CATEGORY","DESCRIPTION", "AMOUNT"  ])
            writer.writeheader()
                        
                
            for expense in expenses:
                if expense["ID"] != ID:
                    writer.writerow(expense)

    elif choice == "no":
        print("thank you for visiting.....❤️")
        print("==========================")

def total_expense():
    choice = input("can you want to see total amount(yes/no) ")
    if choice =="yes":
        AMOUNT =0
        with open("tracker.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)
            expenses=list(reader)
            for row in expenses:
                if len(row) < 5:
                    continue
                AMOUNT+= float(row[4])
        print(AMOUNT)

    else:
        print("thank you for visiting...❤️")
        print("=========================")


import calendar
import datetime
class report():
    def __init__(self):
        today = datetime.date.today()
        last_day = calendar.monthrange(today.year, today.month)[1]
        if today.day == last_day:
            self.genrator()
        else:
            print("today is not a last day")  

    def genrator(self):
        print("monthly report genrated!😊 ")
        print("=========================")


class budget():
    def __init__(self):
            today = datetime.date.today()
            last_day =calendar.monthrange(today.year, today.month)[1]
            if today.day == last_day:
                self.info()

    def info(self):
        choice=input("this month is over do you want to set your monthly budget(yes/no)😊")
        if choice == "yes":
            month = datetime.date.today().strftime("%y-%m")
            amount = input("enter your this month budget. ")
            with open("budget.csv", "a",newline="") as file:
                writer = csv.writer(file)
                if file.tell() == 0:
                    writer.writerow(["month", "amount"])
                writer.writerow([month, amount])

        if choice == "no":
            return


def warning():
    total = 0
    current_date = datetime.date.today().strftime("%y-%m")
    monthly_budget = 0

    with open("budget.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["month"] == current_date:
                monthly_budget = int(row["amount"])
                break

    with open("tracker.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            expense_month = datetime.datetime.strptime(
            row["DATE"], "%Y-%m-%d").strftime("%y-%m")

            if expense_month == current_date:
                total += float(row["AMOUNT"])

    if total > monthly_budget and monthly_budget > 0:
        print("⚠️ WARNING! Monthly budget exceeded!")
def see():
    choice =input("do you want to see your monthly budget expense(yes/no): ")
    if choice =="yes":
        with open("budget.csv", "r") as file:
            reader = csv.DictReader(file)
            expenses = list(reader)
            for row in expenses:
                print(row)
    elif choice == "no":
        print("=======================")
    else:
        print("please enter yes or no")


warning()
def main():
    while True:
        print("PERSONAL EXPENSE TRACKER")
        print("========================")
        print("1. search exepnse😊")
        print("2. add expense😊")
        print("3. view expense😊")
        print("4. update expense😊")
        print("5. delete expense😊")
        print("6. total expense😊")
        print("7. monthly report indicator expense😊")
        print("8. see monthly budget expense")
        print("9. update monthly budget expense😊")
        print("10. exit")
        choice =input("enter your choice: ")

        if choice == "1":
            search_expense()
            
        elif choice == "2" :
            add_expense()
        elif choice == "3":
            view_expense()
        elif choice == "4":
            update_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            total_expense()
        elif choice == "7":
            r = report()
        elif choice == "8":
            see()
        elif choice == "9":
            b=budget()
        elif choice =="10":
            exit()
        else:
            print("is you are a blind please see menu correctly and write and also buy a fucking glasses for your eyes else i destroy your eyes Thank you!😊")
            exit()

if __name__ == "__main__":
    main()    





