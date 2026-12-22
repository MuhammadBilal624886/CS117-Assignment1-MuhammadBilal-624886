#Voltage divider with load
def loaded_divider(vs, r1, r2, rl):
    V_no_load = vs * r2 / (r1 + r2)
    r2_eq = r2 * rl / (r2 + rl)
    V_load = vs * r2_eq / (r1 + r2_eq)
    return round(V_no_load, 2), round(V_load, 2)
res=loaded_divider(12, 1000, 1000, 500)
print(res)
