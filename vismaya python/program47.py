#Built-in Modules
import math
print("\n========== MATH MODULE ==========")
n = int(input("Enter a number: "))

#print("\n========== MATH MODULE ==========")
print("Square root:", math.sqrt(n))
print("Square:", math.pow(n, 2))
print("Factorial:", math.factorial(n))
print("Ceiling:", math.ceil(4.5))
print("Floor:", math.floor(4.5))

print("************************")

import os

print("\n========== OS MODULE ==========")
print("Current directory:", os.getcwd())

print("Files and folders:")
print(os.listdir())

print("Operating system:", os.name)

print("************************")
print("************************")
import random

print("\n========== RANDOM MODULE ==========")
print("Random number:", random.randint(1, 100))

numbers = [10, 20, 30, 40, 50]

print("Random choice:", random.choice(numbers))

random.shuffle(numbers)

print("Shuffled list:", numbers)

print("************************")

import datetime
print("\n========== DATETIME MODULE ==========")
today = datetime.date.today()

#print("\n========== DATETIME MODULE ==========")
print("Today's date:", today)
print("Current year:", today.year)
print("Current month:", today.month)
print("Current day:", today.day)

now = datetime.datetime.now()

print("Current date and time:", now)

print("************************")

import statistics
print("\n========== STATISTICS MODULE ==========")
numbers = [10, 20, 30, 40, 50]

#print("\n========== STATISTICS MODULE ==========")
print("Mean:", statistics.mean(numbers))
print("Median:", statistics.median(numbers))
print("Mode:", statistics.mode(numbers))

print("************************")

import calendar
print("\n========== CALENDAR MODULE ==========")
year = int(input("Enter year: "))
month = int(input("Enter month: "))

#print("\n========== CALENDAR MODULE ==========")
print(calendar.month(year, month))

print("Is leap year:", calendar.isleap(year))

print("************************")

import string

print("\n========== STRING MODULE ==========")
print("Alphabets:", string.ascii_letters)
print("Lowercase:", string.ascii_lowercase)
print("Uppercase:", string.ascii_uppercase)
print("Digits:", string.digits)
print("Punctuation:", string.punctuation)

print("************************")

import sys

print("\n========== SYS MODULE ==========")
print("Python version:", sys.version)
print("Platform:", sys.platform)
print("Maximum integer size:", sys.maxsize)

print("************************")

import time

print("\n========== TIME MODULE ==========")
print("Current time:", time.ctime())

print("Waiting for 3 seconds...")
time.sleep(3)

print("Program completed!")

print("************************")

print("\n========== OTHER BUILT-IN MODULES ==========")
import math
import os
import random
import datetime

n = int(input("Enter a number: "))

print("Square root:", math.sqrt(n))
print("Random number:", random.randint(1, 100))
print("Today's date:", datetime.date.today())
print("Current directory:", os.getcwd())

print("************************")


