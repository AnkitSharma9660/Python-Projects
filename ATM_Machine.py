# ATM Machine
class ATM:
  def __init__(self):
    self.pin = ''
    self.balance = 0
    self.menu()

  def menu(self):
    user_input = int(input("""
    Hello! How would you like to proceed?
    1.press 1 to create pin
    2.press 2 to change pin
    3.press 3 to check balance
    4.press 4 to withdraw
    5.press 5 to deposit
    6.Anything else to exit
    """))
    if user_input == 1:
      self.create_pin()
    elif user_input == 2:
      self.change_pin()
    elif user_input == 3:
      self.check_balance()
    elif user_input == 4:
      self.withdraw()
    elif user_input == 5:
      self.deposit()
    else:
      exit()

  # Create PIN
  def create_pin(self):
    user_pin = input("Enter your PIN :")
    self.pin = user_pin
    user_balance = input("Enter your Balance :")
    self.balance = user_balance
    print("Pin set successfully")
    self.menu()

  def change_pin(self):
    old_pin = input("Enter your old PIN :")
    if old_pin == self.pin:
      new_pin = input("Enter your new PIN :")
      self.pin = new_pin
      print("Pin changed successfully")
    else:
      print("Incorrect PIN")
    self.menu()

  def check_balance(self):
    user_pin = input("Enter your PIN :")
    if user_pin == self.pin:
      print("Your balance is :",self.balance)
    else:
      print("Incorrect PIN")
    self.menu()

  def withdraw(self):
    user_pin = input("Enter your PIN :")
    if user_pin == self.pin:
      amount = int(input("Enter the amount to withdraw :"))
      if amount <= int(self.balance):
        self.balance = int(self.balance) - amount
        print("Withdrawl successful")
      else:
        print("Insufficient balance")
    else:
      print("Incorrect PIN")
    self.menu()

  def deposit(self):
    user_pin = input("Enter your PIN :")
    if user_pin == self.pin:
      amount = int(input("Enter the amount to deposit :"))
      self.balance = int(self.balance) + amount
      print("Deposit successful")
    else:
      print("Incorrect PIN")
    self.menu()

obj = ATM()
