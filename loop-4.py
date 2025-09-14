smallest = None
print("Before: ", smallest)

for itervar in [23, 7, 52, 24, 84, 4, 9, 20, 3]:
    if smallest is None or itervar < smallest:
        smallest = itervar
        print("Loop1: ", smallest, itervar)
    else:
        print("Loop2: ", itervar, smallest)
print("Smallest: ", smallest)