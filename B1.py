#To Print an Ohm Law current table for a fixed 10 ohm resistor.(1 V to 10 V)
resistance=10
for voltage in range(1, 11):
    current=voltage/resistance
    print(f"V = {voltage} V, I = {current:.1f} A")
