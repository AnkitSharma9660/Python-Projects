#Unit Converter
class unit_converter:
    def __init__(self):
      self.temp = 0
      self.length = 0
      self.weigth = 0
      self.menu()

    def menu(self):
      user_input = int(input("""
      1.Press 1 for temperture converter
      2.press 2 for length converter
      3.press 3 for weigth convertor
      4.Anything else to exit
      """))
      if user_input == 1:
        self.temp_converter()
      elif user_input == 2:
        self.length_converter()
      elif user_input == 3:
        self.weigth_converter()
      else:
        exit()

# Temperature converter
    def temp_converter(self):
      user_input = int(input("""
      1.press 1 for celcius to fahrenheit
      2.press 2 for fahrenheit to celcius
      """))
      if user_input == 1:
        C = int(input("Enter temperature in celcius :"))
        F = (9/5 * C) + 32 # Changed 'c' to 'C' to match the variable name
        print('temperature in fahrenheit :',F)
      elif user_input == 2:
        F = int(input("Enter temperature in fahrenheit :"))
        C = (5/9) * (F - 32)
        print('temperature in celcius :',C)
      else:
        print("oops! retry")
      self.menu()

#Length convertor
    def length_converter(self):
      user_input = int(input("""
      1.press 1 for meter to centimeter
      2.press 2 for centimeter to meter
      3.press 3 for kilometer to meter
      4.press 4 for meter to kilometer
      5.press 5 for centimeter to kilometer
      6.press 6 for kilometer to centimeter
      """))
      if user_input == 1:
        m = int(input("Enter length in meter :"))
        cm = m * 100
        print('length in centimeter :',cm)
      elif user_input == 2:
        cm = int(input("Enter length in centimeter :"))
        m = cm / 100
        print('length in meter :',m)
      elif user_input == 3:
        km = int(input("Enter length in kilometer :"))
        m = km * 1000
        print('length in meter :',m)
      elif user_input == 4:
        m = int(input("Enter length in meter :"))
        km = m / 1000
        print('length in kilometer :',km)
      elif user_input == 5:
        cm = int(input("Enter length in centimeter :"))
        km = cm / 100000
        print('length in kilometer :',km)
      elif user_input == 6:
        km = int(input("Enter length in kilometer :"))
        cm = km * 100000
        print('length in centimeter :',cm)
      else:
        print("oops! retry")
      self.menu()

    # Weigth Converter
    def weigth_converter(self):
      user_input = int(input("""
      1.press 1 for kilogram to gram
      2.press 2 for gram to kilogram
      3.press 3 for kilogram to pound
      4.press 4 for pound to kilogram
      5.press 5 for gram to pound
      6.press 6 for pound to gram
      """))
      if user_input == 1:
        kg = int(input("Enter weight in kilogram :"))
        g = kg * 1000
        print('weight in gram :',g)
      elif user_input == 2:
        g = int(input("Enter weight in gram :"))
        kg = g / 1000
        print('weight in kilogram :',kg)
      elif user_input == 3:
        kg = int(input("Enter weight in kilogram :"))
        p = kg * 2.205
        print('weight in pound :',p)
      elif user_input == 4:
        p = int(input("Enter weight in pound :"))
        kg = p / 2.205
        print('weight in kilogram :',kg)
      elif user_input == 5:
        g = int(input("Enter weight in gram :"))
        p = g / 454
        print('weight in pound :',p)
      elif user_input == 6:
        p = int(input("Enter weight in pound :"))
        g = p * 454
        print('weight in gram :',g)
      else:
        print("oops! retry")
      self.menu()

obj = unit_converter()
