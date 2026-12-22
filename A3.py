#Return the digit matching to the first resistor colour band
colour_codes = {"black": 0,"brown": 1,"red": 2,"orange": 3,"yellow": 4,"green": 5,"blue": 6,"violet": 7,"grey": 8,"white": 9,}
band_colour = input("Enter band colour: ").lower()
if band_colour in colour_codes:
    print(f"= {colour_codes[band_colour]}")
else:
    print("Invalid Color")
