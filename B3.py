#Analyzing the sensor voltage readings in a single loop without built in aggregates
Readings= (3.3, 3.1, 3.4, 2.9, 3.6, 3.0, 3.2)
above_threshold_count=0
highest=Readings[0]
lowest=Readings[0]
total=0.0
count=0
for voltage in Readings:
    if voltage > 3.2:
        above_threshold_count += 1
    if voltage > highest:
        highest = voltage
    if voltage < lowest:
        lowest = voltage
    total += voltage
    count += 1
average=total/count
print(f"Readings above 3.2 V: {above_threshold_count}")
print(f"Highest: {highest} V")
print(f"Lowest: {lowest} V")
print(f"Average: {average:.2f} V")
