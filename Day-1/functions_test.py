#funtion=kaam
#scripting=set of instruction

#ek kaam karo2 num ka input lo
#sum print kara do

def sum_of_num():#function definition (kaam)

    num1=int(input("enter num1")) #steps
    num2=int(input("enter num2")) #steps

    sum=num1+num2 #steps
    print(sum) #steps

#--------------------
env=input("enter the environment :") #taking inout from user (keyboard)

print ("the user input env is : ",env)

if env=="prod":
    sum_of_num()#function calling
    
#--------------------------------------
def take_backup():
    print("backup script started.....")

day=input("enter a day :")

if day=="monday":
        take_backup()#function calling
        
