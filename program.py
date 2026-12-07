# basic calculator that performs addition, subtraction, multication and division 

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
print("""Choose an operation:
1. Addition
2. Subtraction
3. Multiplication
4. Division""")
op=input()
if op=="1" or op=="Addition" or op=="addition":
    print(f"Result = {num1+num2}")
elif op=="2" or op=="Subtraction" or op=="subtraction":
    print(f"Result = {num1-num2}")
elif op=="3" or op=="Multiplication" or op=="multiplication":
    print(f"Result = {num1*num2}")
elif op=="4" or op=="Division" or op=="division":
    print(f"Result = {num1/num2}")
else:
    print("Enter correct input")


