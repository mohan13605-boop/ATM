#nested if
'''a= 50

if a>40:
    print("Correct")#print
    if a>30:
        print("again correct")#print
    else:
        print("not correct")
else:
    print("again not correcrt")'''

'''b= 30

if b>45:
    print("correct")
    if b>20:
        print("again correct")
    else:
        print("not correct")
else:
    print("again not correct")#print'''


#Python loop
#for loop 
#range(start,stop-1,step-1)
'''for neeraj in range (1,20,4):
    print(neeraj)'''

#table 
'''for j in range (1,11):
    print("5*",j,"=",5*j)

for neeraj in range (1,11):
    print("10 +",neeraj,"=",5+neeraj)'''

'''for x in range (1,11):
    print(x ,"**2","=",x**2)'''


'''for hello in range (1,6):
    print("hello")'''

#break statement
'''fruits = ["apple","banana","grapes","mango","orange"]
for j in fruits:
    print(j)
    if j=="grapes":
        break
    else:
        print(j)'''

#continue statement

"""fruits = ["apple","banana","grapes","mango","orange"]
for x in fruits:
    if x=="mango":
        continue
    print(x)
    """

"""for k in range (1,11):
    print(k)
    if k==4:
        break"""


"""for j in range (1,11):
    if j==5:
        continue
    print(j)"""


#while loop
"""i=1
while (i<10):
    print(i)
    i+=1"""


"""j=1
while (j<11):
    print("2*",j,"=",2*j)
    j+=1
    if (j==5):
        break"""

j=1
while (j<10):
    j+=1
    if (j==5):
        continue
    print("2*",j,"=",j*2)
        