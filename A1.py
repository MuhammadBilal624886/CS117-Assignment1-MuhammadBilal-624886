#Checking whether a fuse will blow using Ohm Law.
Voltage=float(input("Enter voltage(V):"))
Resistance=float(input("Enter resistance(ohm):"))
if Resistance <= 0:
    print("Invalid Resistance")
else:
    current= Voltage/Resistance
    print(f"Current = {current} A")
    if current>2:
        print("fuse will blow")
    else:
        print("circuit is safe")
