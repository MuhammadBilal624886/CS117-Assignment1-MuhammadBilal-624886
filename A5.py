#To Find the smallest and largest of three resistors using if,elif,else only
resistor1=float(input("Enter R1:"))
resistor2=float(input("Enter R2:"))
resistor3=float(input("Enter R3: "))
if resistor1 <= resistor2 and resistor1 <= resistor3:
    smallest = resistor1
elif resistor2 <= resistor1 and resistor2 <= resistor3:
    smallest = resistor2
else:
    smallest = resistor3
if resistor1 >= resistor2 and resistor1 >= resistor3:
    largest = resistor1
elif resistor2 >= resistor1 and resistor2 >= resistor3:
    largest = resistor2
else:
    largest = resistor3
print(f"Smallest = {smallest:g} ohm")
print(f"Largest = {largest:g} ohm")
