x=int(input("select an operation you want to perform :  \n 1.Addition \n 2.Multiplication \n 3.Subtraction \n 4.Division \n"))
a=int(input("enter the first value :"))
b=int(input("enter the second value :"))
res=""
if x==1:
    res=(a+b)
elif x==2:
    res=(a*b)
elif x==3:
    res=(a-b)
elif x==4:
    res=(a/b)
else:
    print("enter the the correct option (1-4)")

print("this is the value of this operation :",res)

