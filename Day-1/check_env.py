#get the environment from user and print it

env=input("enter the environment :") #taking inout from user (keyboard)

print ("the user input env is : ",env)

# == != <= >= < >
if env=="prd":
    print("don't deploy on friday")
elif env=="stg":
    print("take backup and test well")
else:
    print("safe tod deploy anyday")


a=int(input("enter a num1"))
b=int(input("enter a num2"))

print("multiplication is ",a*b)
print("Division is",a/b) 