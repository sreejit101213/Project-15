def add (P, Q):
    return P + Q
def subtract (P, Q):
    return P - Q
def multiply (P, Q):
    return P * Q
def divide (P, Q):
    return P / Q

print ("Please select operation to complete calculation")
print ("a. Add")
print ("b. Subract")
print ("c. Multiply")
print ("d. Divide")

choice = input("Please enter operation to use (a/b/c/d): ")

num1 = int(input("Please enter the first number"))
num2 = int(input("Please enter the second number: "))

if choice == "a":
    print (num1, " + ", num2, " = ", add (num1, num2))

elif choice == "b":
    print (num1, " - ", num2, " = ", subtract (num1, num2))

elif choice == "c":
    print (num1, " * ", num2, " = ", multiply (num1, num2))

elif choice == "d":
    print (num1, " / ", num2, " = ", divide (num1, num2))
else:
    print ("This is an invalid input")
