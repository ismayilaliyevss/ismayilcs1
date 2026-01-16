#string slicing and string methods
s="Computer Science"
print(s[:8:1])
print(s.split()[0])

#john doe problem
name="John Doe" 
loc=name.find(' ')    #finding of the space: because first name and last name are separated by space
first_name=name[0:loc]
last_name=name[loc+1:]
print(last_name, first_name)

high_score = 0
result = 0
while True:                                                     #until we are getting input from user: while will be true
    score=int(input("Enter your game score(-1 for quit): "))
    if score==-1:
        break                                                   #if user wants to quit from program, user just need to press -1
    result+=score                                               #summing up all the scores entered by user                                       
    high_score=max(high_score, score)                           #finding the highest score among all the scores entered by user

print(f"Your total score is: {result}")
print(f"Your highest score is: {high_score}")

# This script prompts the user to input two integers and performs division.
# It includes input validation to ensure only integers are accepted,
# and handles division by zero errors gracefully.

print("input two integers for division")

def my_input():
    try:
        value = int(input("enter an integer: "))
        return value
    except:
        print("type error")
        return my_input()

dividend = my_input()
divisor = my_input() 


try:
    print(f"The division of {dividend} by {divisor} is : {dividend/divisor}")
except:
    print("can't divide by zero")
finally:
    print("please restart program")


dividend = int(input("Enter the dividend: "))
divisor = int(input("Enter the divisor: "))

try:
    print(f"Result of division: {dividend / divisor}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
finally:
    print("please re-run the program")