#sort measured 100ohm resistors into 1%, 5%, and reject tolerance bins
tolerance1_count=0
tolerance5_count=0
reject_count= 0
while True:
    resistance=float(input("Enter measured resistance (0 to stop):"))
    if resistance==0:
        break
    if 99.0 <= resistance <= 101.0:
        tolerance_1count += 1
    elif 95.0 <= resistance <= 105.0:
        tolerance_5count += 1
    else:
        reject_count += 1
print(f"1% tolerance: {tolerance_1count}")
print(f"5% tolerance: {tolerance_5count}")
print(f"Reject: {reject_count}")
