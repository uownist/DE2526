# class use kore duiti number er +, -, * and / nirnoyer program lekho
class Calculator:
    def calculate(self, a, b):
        # addition
        print(f"Addition {a} + {b} -> {a + b}")

        # subtraction
        print(f"Substraction {a} - {b} -> {a - b}")

        # multiplication
        print(f"Multiplication {a} x {b} -> {a * b}")

        # division
        if b != 0:
            print(f"Division {a} / {b} -> {a / b}")
        else:
            print(f"{a} is not divisable by {b}, please try again!")


# create object
uownist = Calculator()
uownist.calculate(5, 6)

print("\n")


# =====================
# inheritance and polymorphism use kore ekti python programm likho
# =====================
class Animal:
    def __init__(self, name):
        self.name = name

    def run(self):
        print(f"{self.name} runs fast")


class Turtle(Animal):
    def run(self):
        print(f"{self.name} runs slowly")


ani_one = Animal("Tiger")
ani_two = Turtle("Cat")

ani_one.run()
ani_two.run()


print("\n")


# ==================
# find factorial mark
# ==================
def fact(n):
    if n == 0:
        return 1
    else:
        return n * fact(n - 1)


n = int(input("Enter a positive number: "))
if n < 0:
    print(f"You entered a negative number which is {n}, so please try again!")
else:
    print(f"The number of factorial {n} is: {fact(n)}")


print("\n")


# ==================
# check prime number using function
# ==================
def check_prime(n):
    if n == 1:
        return 0
    else:
        for i in range(2, n):
            if n % i == 0:
                return 0

        return 1


num = int(input("Enter a number to check prime or not: "))

if check_prime(num) == 1:
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")


print("\n")


# ====================
# function use kore 1-100 porjonto odd numbers er summation ber korar program
def summation():
    total_sum = 0

    for i in range(1, 101):
        if i % 2 != 0:
            total_sum += i

    print(f"Total sum of odd numbers between 1-100 is: {total_sum}")


summation()

print("\n")


# =====================
# find triangle are
# =====================
import math


def triangle_area():
    a = int(input("Enter the value of a: "))
    b = int(input("Enter the value of b: "))
    c = int(input("Enter the value of c: "))

    if (a + b) > c and (b + c) > a and (a + c) > b:
        s = (a + b + c) / 2
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        print(f"The area of this trianlge is: {area}")
    else:
        print("Trianlge is not possible")


triangle_area()

print("\n")


# ====================
# class use kore trivuj er khetrofol ber kora
# ====================
class Triangle:
    def __init__(self, a, b, c):
        import math

        if (a + b) > c and (b + c) > a and (a + c) > b:
            s = (a + b + c) / 2
            area = math.sqrt(s * (s - a) * (s - b) * (s - c))
            print(f"Trianlge area is: {area}")
        else:
            print("Triangle is not possible")


a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))

t_area = Triangle(a, b, c)

print("\n")


# ===============================
# tinti numbers er moddhe big number ber korar program using class
# ===============================
class max3num:
    def __init__(self, a, b, c):
        if a > b and a > c:
            print(f"{a} is maximum number")
        elif b > a and b > c:
            print(f"{b} is maximum number")
        else:
            print(f"{c} is maximum number")


n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))
n3 = int(input("Enter the third number: "))
max3num = max3num(n1, n2, n3)

print("\n")


# ====================
# dighat somikoron er mul nirnoy using class
# ====================
class QuardraticEq:
    def __init__(self, a, b, c):
        import math

        d = (b * b) - (4 * a * c)

        if d < 0:
            print("Roots Aare imaginary")
        else:
            x1 = (-b + math.sqrt(d)) / 2
            x2 = (-b - math.sqrt(d)) / 2
            print("X1=%.2f" % x1, "X2=%.2f" % x2)
            print("Roots are real")


x = int(input("X = "))
y = int(input("Y = "))
z = int(input("Z = "))
qrdeq = QuardraticEq(x, y, z)
