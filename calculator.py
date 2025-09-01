print ("Welcome To Ivan's Calculator")

num1 = float(input("Enter first number: "))

print("Choose operation: +, -, *, / ")
Operation = input("Enter operation:")

num2 = float(input("Enter second number"))

if Operation == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")

elif operation =="-":
     result = num1 - num2
     print(f"{num1} - {num2} = {result}")

elif operation == "*":
     result = num1 * num2 
     print (f" {num1} * {num2} = {result}")

elif operation == "/":
     if num2 == 0:
          print ("Error: Cannot divide by Zero")
     else:
     result = num1 / num2
     print (f" {num1} / {num2} = {result}")


else:
print ("Invalid Operation! Use +, -, *, or / ")


