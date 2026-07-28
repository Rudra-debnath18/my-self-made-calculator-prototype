A = float(input("Enter your first number :"))
B = float(input("Enter your second number :"))

print("do you want to add(add) or subtract(sub) ?")

add = A + B 
sub = A - B
mul = A*B
div = A/B
order =input("add or sub :").lower()

if order == "add":
    print(add)

elif order =="mul": 
    print(mul)

if order =="div":
    print(div)

elif order =="sub":
    print(sub)
