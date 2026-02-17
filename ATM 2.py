print("Welcome ATM machine")
Pin="4545"
balance= 50000
Pin2 =(input("Enter your PIN ="))

if Pin2 != Pin:
    print("inVaild PIN")
    

else:
    print("vaild PIN")

while True :
    if Pin2 != Pin :
        #print("inVaild PIN")
        break
    print("your option")
    print("1:Balance")
    print("2:Deposit")
    print("3:Withdraw")
    print("4:Exit")
    option=int(input("choose option 1-4 ="))
    if option ==1:
        print("current balance",balance)
        #break
    elif option == 2:
        Jama =int(input("Enter Amount ="))
        balance = balance + Jama
        print("Deposit successful")
        #break
    elif option == 3:
        debit = int(input("Enter Amount ="))
        if debit > balance:
            print("Insufficient Balance")
        else:
            balance = balance - debit
            print("Debit successful ")
            print("Current balance =", balance)


    elif option == 4:
        print("Thanks")
        break
    else:
        print("Invaild option")


        
            


         
    
    