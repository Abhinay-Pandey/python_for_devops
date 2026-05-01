import psutil

#aapko kaam karna hai user se CPU threshhold lo
#current cpu usage pata karo
#agar cpu usage threshold hua hai email kar do

def check_cpu_threshold():
    user_cpu=int(input("enter cpu threshold :"))
    
    current_cpu= psutil.cpu_percent(interval=1)
    print("current CPU percentage",psutil.cpu_percent(interval=1))
    if current_cpu>user_cpu:
        print("CPU Alert ! Email Sent .....")
    
    else:
        print ("CPU health Good !")
        

check_cpu_threshold()
disk=psutil.disk_usage('/')
print(disk)