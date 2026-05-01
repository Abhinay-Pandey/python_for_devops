text="Chapter-1"
num=3.1458463931
print(f"|{text:<15}|") #left alignment
print(f"|{text:>15}|") #right alignment
print(f"|{text:^15}|") #center alignment

print(f"{text:.<20}")# padding right with dots
print(f"{text:*>20}")# left padding
print(f"{text:_^20}")# center padding

print(f"{num:.2f}")
print(f"{num:.3f}")