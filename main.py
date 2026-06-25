import csv
import datetime
from token import STRING
from datetime import datetime

class Expenses:
    next_id = 0
    def __init__(self, description = None, amount = None, created_at = None, id = None):
        if id is None:
            self._id = Expenses.next_id + 1
        else:
            self._id = id
        Expenses.next_id += 1
        self._description = description
        self._amount = amount
        if created_at is None:
            self.created_at = str(datetime.now())
        else :
            self.created_at = created_at
    def __str__(self):
        return str(f"ID: {self.id}, Description: {self._description}, Amount: {self._amount}, Created at: {self.created_at}")

    @property
    def id(self):
        return self._id

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = value

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        self._amount = value


expenses = []

with open("data.csv", newline='', encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        expenses.append(Expenses(row[1], row[2], row[3], row[0]))

expenses.append(Expenses("First expense", 100))
expenses.append(Expenses("Second expense", 150))

def add_expense():
    print("Enter description and expense:")
    description = input()
    print("Enter amount:")
    amount = int(input())
    if amount > 0:
        expenses.append(Expenses(description, amount))
        print("Expenses added.")
    else:
        print("Amount can't be negative.")
        return

def update_expense():
    print("Enter description or id of expenses:")
    temp = input()
    if temp is STRING:
       for expense in expenses:
           if expense.description == temp:
               print("Enter new description:")
               expense.description = input()
               print("Enter new amount:")
               expense.amount = input()
               print("Expenses updated.")
    elif temp is int:
        for expense in expenses:
            if expense.id == temp:
                print("Enter new description:")
                expense.description = input()
                print("Enter new amount:")
                expense.amount = input()
                print("Expenses updated.")

def delete_expense():
    print("Enter description of expenses:")
    temp = input()
    for expense in expenses:
        if expense.description == temp:
            expenses.remove(expense)
            print("Expenses removed.")

def list_expenses():
    print("List of expenses:")
    for expense in expenses:
        print(expense)

def summary_expenses():
    summary_exp = 0
    for expense in expenses:
        summary_exp += expense.amount
    print(f"Summary of expenses: {summary_exp}")

def summary_monthly_expenses():
    print("Enter month you need: (05,06,07,...)")
    month = input()
    summary_monthly_exp = 0
    for expense in expenses:
        if f"-{month}-" in expense.created_at :
            summary_monthly_exp += expense.amount
    print(f"Summary of monthly expenses: {summary_monthly_exp}")


while True:
    print("\nAvailable commands:")
    print("1 - Add expanse")
    print("2 - Update expanse")
    print("3 - Delete expanse")
    print("4 - Summary expenses")
    print("5 - List expanses")
    print("6 - Summary monthly expenses")
    print("0 - Exit")

    command = input("Choose command: ")

    if command == "1":
        add_expense()
    elif command == "2":
        update_expense()
    elif command == "3":
        delete_expense()
    elif command == "4":
        summary_expenses()
    elif command == "5":
        list_expenses()
    elif command == "6":
        summary_monthly_expenses()
    elif command == "0":
        print("Exit")
        with open("data.csv", "w", newline='', encoding="utf-8") as file:
            writer = csv.writer(file)

            for expense in expenses:

                writer.writerow([ expense.id, expense.description, expense.amount, expense.created_at])
        break
    else:
        print("Unknown command")
