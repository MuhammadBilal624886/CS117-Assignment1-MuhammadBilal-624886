#To find the longest strictly decreasing streak in battery voltage readings
Voltages= [12.6, 12.5, 12.5, 12.3, 12.1, 11.9, 12.0, 11.8, 11.6, 11.5, 11.5, 11.2]
current_streak=0
current_start=Voltages[0]
best_streak= 0
best_start= Voltages[0]
best_end= Voltages[0]
for i in range(1, len(Voltages)):
    if voltages[i] < Voltages[i - 1]:
        if current_streak == 0:
            current_start = Voltages[i - 1]
        current_streak += 1
        if current_streak > best_streak:
            best_streak= current_streak
            best_start= current_start
            best_end= voltages[i]
    else:
        current_streak = 0
print(f"Longest continuous drop: {best_streak} minutes")
print(f"Started at: {best_start} V")
print(f"Ended at: {best_end} V")
