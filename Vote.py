print("Vote")
Age= int(input("Enter Age"))
Gender= str(input("Enter Gender = M , F"))     
Country= str(input("Enter Country"))   
            
if Age>=18 and Gender == "M" and Country == "Ind":
    print("Allowed")
            
elif Age<18 or Age<0:
    print("NOT ALLOWED")

elif Gender== "F":
    print("NOT ALLOWED")

elif Country !== "Ind":
    print("NOT ALLOWED")

else:
    print("NOT ALLOWED")