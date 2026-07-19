A = float(input("Enter your first number :"))
B = float(input("Enter your second number :"))

print("do you want to add or subtract ?")

add = A + B 
sub = A - B

order =input("add or sub :").lower()

if order == "add":
    print(add)
else:
    print(sub)
