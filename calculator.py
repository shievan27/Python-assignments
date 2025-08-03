num1 =float(input("input the first number:"))

operation=input("input the operation(+, /, *, -):")

num2 =float(input("input the second number: "))

# performing the operation

if operation == '+':
   result = num1 + num2

elif operation == '-':
   result = num1 - num2

elif operation == '*':
   result = num1 * num2

elif operation == '/': 
   if num2 != 0:
      result = num1 / num2
   else :
      result ="Error: cannot divide by zero."

else:
   result ="Erro: invalid operation"

# result
print("Result:", result)



