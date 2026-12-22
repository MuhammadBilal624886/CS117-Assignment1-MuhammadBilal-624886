#parallel resistors
def parallel_resistance(resistors):
    total=0
    for r in resistors:
        total=total + 1 / r
    ans=1 / total
    return round(ans, 2)
print(parallel_resistance([10, 10]))
print(parallel_resistance([100, 200, 300]))
