
for i in range(5):

    env=input("enter the environment :") #taking inout from user (keyboard)

    print ("the user input env is : ",env)

    # == != <= >= < >
    if env=="prd":
        print("don't deploy on friday")
    elif env=="stg":
        print("take backup and test well")
    else:
        print("safe tod deploy anyday")


