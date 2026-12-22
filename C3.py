#decimal to binary
def decimal_to_binary(n):
    if n==0:
        return "0"
    biniry=""
    while n > 0:
        rem=n % 2
        biniry = str(rem) + binary
        n=n // 2
    return binary
print(decimal_to_binary(10))
print(decimal_to_binary(25))
