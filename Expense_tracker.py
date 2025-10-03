# Expense Tracker

import pandas as pd
import os
from datetime import datetime
from tabulate import tabulate   # for clean table formatting

FILE_NAME = "expenses.csv"

class ExpenseTracker:
    def __init__(self):
        if os.path.exists(FILE_NAME):
            self.df = pd.read_csv(FILE_NAME)
            # Ensure 'Date' column is datetime
            self.df["Date"] = pd.to_datetime(self.df["Date"], errors='coerce')
        else:
            self.df = pd.DataFrame(columns=["Date", "Category", "Amount"])

    def add_expense(self):
        date_str = input("Enter date (YYYY-MM-DD) : ")
        if date_str.strip() == "":
            date = datetime.today().strftime("%Y-%m-%d")
        else:
            date = date_str

        category = input("Enter category (Food, Transport, Shopping, etc.): ")
        amount = float(input("Enter amount: "))

        # Ensure correct date format
        date_formatted = pd.to_datetime(date).strftime("%Y-%m-%d")

        new_entry = {"Date": date_formatted, "Category": category, "Amount": amount}
        self.df = pd.concat([self.df, pd.DataFrame([new_entry])], ignore_index=True)
        self.df["Date"] = pd.to_datetime(self.df["Date"], format="%Y-%m-%d")
        self.df.to_csv(FILE_NAME, index=False)
        print("Expense added successfully!")

    def view_expenses(self):
        if self.df.empty:
            print("No expenses recorded yet.")
        else:
            print("\n--- All Expenses ---")
            df_display = self.df.copy()
            df_display["Date"] = df_display["Date"].dt.strftime("%Y-%m-%d")
            df_display.index = df_display.index + 1   # Start index from 1
            print(tabulate(df_display, headers="keys", tablefmt="plain", showindex=True))
            print("--------------------")

    def delete_expense(self):
        self.view_expenses()
        if self.df.empty:
            return
        try:
            idx = int(input("Enter the index of the expense to delete: ")) - 1
            if 0 <= idx < len(self.df):
                self.df = self.df.drop(idx).reset_index(drop=True)
                self.df.to_csv(FILE_NAME, index=False)
                print("Expense deleted successfully!")
            else:
                print("Invalid index.")
        except ValueError:
            print("Invalid input. Please enter a valid integer index.")

    def weekly_summary(self):
        if self.df.empty:
            print("No expenses to summarize.")
            return
        self.df["Date"] = pd.to_datetime(self.df["Date"], errors='coerce')
        self.df["Week"] = self.df["Date"].dt.to_period("W")
        summary = self.df.groupby("Week")["Amount"].sum().reset_index()

        print("\n--- Weekly Summary ---")
        print(tabulate(summary, headers=["Week", "Total Amount"], tablefmt="plain", showindex=False))
        print("----------------------")

    def monthly_summary(self):
        if self.df.empty:
            print("No expenses to summarize.")
            return
        self.df["Date"] = pd.to_datetime(self.df["Date"], errors='coerce')
        self.df["Month"] = self.df["Date"].dt.to_period("M")
        summary = self.df.groupby("Month")["Amount"].sum().reset_index()

        print("\n--- Monthly Summary ---")
        print(tabulate(summary, headers=["Month", "Total Amount"], tablefmt="plain", showindex=False))
        print("-----------------------")

    def menu(self):
        while True:
            print("\nExpense Tracker")
            print("1. Add Expense")
            print("2. View All Expenses")
            print("3. Delete Expense")
            print("4. Weekly Summary")
            print("5. Monthly Summary")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.delete_expense()
            elif choice == "4":
                self.weekly_summary()
            elif choice == "5":
                self.monthly_summary()
            elif choice == "6":
                print("Exiting... Goodbye!")
                break
            else:
                print("Invalid choice! Try again.")

# Run the program
if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.menu()
