#Finding current direction from the sign of the current value
Current=float(input("Enter current in (A):"))
if Current > 0:
    print("Current flows from A to B")
elif Current < 0:
    print("Current flows from B to A")
else:
    print("No Current flow")
