#Compute AND, OR, and XOR gate outputs for two binary inputs
bita = int(input("Enter A:"))
bitb = int(input("Enter B:"))
if (bita != 0 and bita != 1) or (bitb != 0 and bitb != 1):
    print("Bits must be 0 or 1")
else:
    and_out = 1 if (bita == 1 and bitb == 1) else 0
    or_out = 1 if (bita == 1 or bitb == 1) else 0
    xor_out = 1 if bita != bitb else 0
    print(f"AND = {and_out}")
    print(f"OR = {or_out}")
    print(f"XOR = {xor_out}")
