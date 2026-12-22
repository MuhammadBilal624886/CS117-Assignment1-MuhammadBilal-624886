#To calculate total series resistance for N resistors using a loop
count=int(input("How many resistors?"))
Totalresistance=0.0
for index in range(1, count + 1):
    resistor =float(input(f"Enter R{index}: "))
    Totalresistance += resistor
print(f"Total resistance = {Totalresistance:g} ohm")
