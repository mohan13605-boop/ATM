print("welcome to python based calculator")

num1=float(input("enter first number :"))
num2=float(input("enter second number :"))

print("\nchoose options")
print("+")
print("-")
print("*")
print("/")
print("%")
print("**")
print("//")

calculate =input("enter options: ")
if calculate=="+" or "add":
    print("addition =",num1+num2)

elif calculate=="-" or "sub":
    print("subtraction=",num1-num2)


elif calculate=="/":
    print("divide=",num1/num2)


elif calculate=="*":
    print("multiply=",num1*num2)


elif calculate=="%" or "remainder":
    print("remainder=",num1%num2)

elif calculate=="**":
    print("power=",num1**num2)

elif calculate=="//":
    print("floor division=",num1//num2)
else:
    print("no such operator")
