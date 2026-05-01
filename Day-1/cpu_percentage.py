import psutil

def check_cpu():
    # Consistency: Clear prompt and interval handling
    user_cpu = int(input("Enter the threshold for CPU %: "))
    current_cpu = psutil.cpu_percent(interval=1)
    print(f"Current CPU Usage: {current_cpu}%")
    
    if current_cpu > user_cpu:
        print(f"⚠️ CPU Alert! Usage ({current_cpu}%) exceeded threshold ({user_cpu}%)")
    else:
        print("✅ CPU Health good.")

def check_disk():
    # Consistency: Using 'Disk' labels instead of 'Memory' to avoid confusion with RAM
    disk_threshold = int(input("Enter the disk threshold %: "))
    usage = psutil.disk_usage('/')
    
    total_gb = usage.total / (1024**3)
    used_gb = usage.used / (1024**3)
    free_gb = usage.free / (1024**3)
    
    print(f"\nTotal Disk Space: {total_gb:.2f} GB")
    print(f"Used Disk Space:  {used_gb:.2f} GB")
    print(f"Free Disk Space:  {free_gb:.2f} GB")
    print(f"Usage Percent:    {usage.percent}%")
    
    if usage.percent > disk_threshold:
        print(f"⚠️ Alert! Disk Usage is above {disk_threshold}%")
    else:
        print("✅ Disk Usage under threshold!")
    
def check_memory():
    # Consistency: Using .percent and .available for a true 'Health' check
    memory_threshold = int(input("Enter the RAM threshold %: "))
    mem = psutil.virtual_memory()
    
    total_gb = mem.total / (1024**3)
    available_gb = mem.available / (1024**3)
    used_gb = (mem.total - mem.available) / (1024**3)
    
    print(f"\nTotal RAM:     {total_gb:.2f} GB")
    print(f"Used RAM:      {used_gb:.2f} GB")
    print(f"Available RAM: {available_gb:.2f} GB")
    print(f"Usage Percent: {mem.percent}%")
    
    if mem.percent > memory_threshold:
        print(f"⚠️ RAM Alert! Usage is at {mem.percent}%")
    else:
        print("✅ RAM Health good.")

while True:
    print("\n" + "="*30)
    print("   SYSTEM MONITOR MENU")
    print("="*30)
    print("1. Check CPU")
    print("2. Check Disk")
    print("3. Check Memory")
    print("q. Exit")
    
    choice = input("\nSelect an option >> ").lower() # .lower() makes 'Q' or 'q' work
    
    if choice == "1":
        check_cpu()
    elif choice == "2":
        check_disk()
    elif choice == "3":
        check_memory()
    elif choice == "q":
        print("Exiting program... Goodbye!")
        break
    else:
        print("❌ Invalid input. Please enter 1, 2, 3, or q.")