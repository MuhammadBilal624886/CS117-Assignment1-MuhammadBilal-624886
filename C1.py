#Calculating current and dissipated power using separate functions
def ohms_current(voltage, resistance):
    return voltage / resistance
def power_dissipated(current, resistance):
    return (current ** 2) * resistance
voltage=12
resistance=6
current=ohms_current(voltage, resistance)
power=power_dissipated(current, resistance)
print(f"Current = {current} A")
print(f"Power = {power} W")
