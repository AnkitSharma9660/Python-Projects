# create Fraction Datatype
class fraction:
  #Parameterized Constructor
  def __init__(self,x,y):
    self.num = x
    self.den = y

  def __str__(self):
    return '{}/{}'.format(self.num,self.den)

  def __add__(self,other):
    new_num = self.num * other.den + other.num * self.den
    new_den = self.den * other.den
    return '{}/{}'.format(new_num,new_den)

  def __sub__(self,other):
    new_num = self.num * other.den - other.num * self.den
    new_den = self.den * other.den
    return '{}/{}'.format(new_num,new_den)

  def __mul__(self,other):
    new_num = self.num * other.num
    new_den = self.den * other.den
    return '{}/{}'.format(new_num,new_den)

  def __truediv__(self,other):
    new_num = self.num * other.den
    new_den = self.den * other.num
    return '{}/{}'.format(new_num,new_den)

  def convert_to_decimal(self):
    return self.num/self.den

  @classmethod
  def from_input(cls):
    fraction_str = input("Enter a fraction (e.g., 3/4): ")
    try:
      numerator, denominator = map(int, fraction_str.split('/'))
      return cls(numerator, denominator)
    except ValueError:
      print("Invalid fraction format. Please enter in the format numerator/denominator.")
      return None # Or handle the error as appropriate

  @staticmethod
  def perform_operation(frac1, frac2):
    operation = input("Enter the operation (+, -, *, /): ")
    if operation == '+':
      print("Result:", frac1 + frac2)
    elif operation == '-':
      print("Result:", frac1 - frac2)
    elif operation == '*':
      print("Result:", frac1 * frac2)
    elif operation == '/':
      print("Result:", frac1 / frac2)
    else:
      print("Invalid operation")


fr1 = fraction.from_input()
fr2 = fraction.from_input()

if fr1 and fr2:
  fraction.perform_operation(fr1, fr2)