#quantity = int(input("Enter a quantity: "))
#price = float(input("Enter a price: "))
#print (quantity * price)

# 1st Question: Salary Calculator
#Salary = int(input("Enter your per day Salary: "))
#days = int(input("Enter number of days: "))
#Total_Salary = print("Total Salary", Salary*days)

# 2nd Question: Student Marks
#sub1 = int(input("Enter marks of subject 1: "))
#sub2 = int(input("Enter marks of subject 2: "))
#sub3 = int(input("Enter marks of subject 3: "))

#total = sub1 + sub2 + sub3
#average = total / 3

#print("Total Marks:", total)
#print("Average Marks:", average")

#i = 1
#n = int(input("Enter a number: "))
#while i <= 10:
#    print(n * i)
  #  i += 1
#print('hello words')

# Currency.py

#a = int(input("Enter How Many Pesos is left: "))
#b = int(input("Enter How Many Soles is left: "))
#c = int(input("Enter Hpw Many Reais is left: "))

#USD = (a * 0.00025) + (b * 0.30) + (c * 0.19)

#print(USD)

#Grades = int(input("Enteer a number: "))

#if Grades <= 35
 # print("Congrates You are passed")
#else:  
 # print("Sorry You are failed")  

import random
number = random.randint(1,6)
attempt = 0
max_attempt = 6

while attempt < max_attempt:
    Guess = int(input("Enter a number between 1 to 6: "))
    attempt += 1
    if Guess>number:
        print("Too High")
    elif Guess<number:
        print("Too Low")
    else:
        print("Congratulations! You guessed the number in", attempt, "attempts.")
        break
    if attempt != max_attempt:           
        print("You have", max_attempt - attempt, "attempts left.")