A = float(input("Enter your first number :"))
B = float(input("Enter your second number :"))

print("Do you want to add(+),sub(-),multiply(*)div(/)")

order =input("Enter operation: ")

if order == "+":
    print(A + B)

elif order =="*": 
    print(A * B)

elif order =="-":
    print(A - B)
    
elif order =="/":
    if B == 0:
        print("invalid operation")
    else:
        print(A/B)
  
