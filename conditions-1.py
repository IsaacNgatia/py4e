x =5
if x < 10:
    print("x is less than 10")
if x > 10:
    print("x is greater than 10")
if x <= 5:
    print("x is less than or equal to 5")
if x >= 5:
    print("x is greater than or equal to 5")
if x == 5:
    print("x is equal to 5")
if x != 5:
    print("x is not equal to 5")
if x < 10 and x != 5:
    print("x is less than 10 and not equal to 5")
if x < 10 or x != 5:
    print("x is less than 10 or not equal to 5")
if not x > 10:
    print("x is not greater than 10")
if not x < 10:
    print("x is not less than 10")
if x < 10 and x == 5:
    print("x is less than 10 and equal to 5")
if x < 10 or x == 5:
    print("x is less than 10 or equal to 5")
if not x > 10 and x == 5:
    print("x is not greater than 10 and equal to 5")
if not x < 10 or x == 5:
    print("x is not less than 10 or equal to 5")
if (x < 10 and x != 5) or (x > 0 and x < 5):
    print("x is less than 10 and not equal to 5, or x is greater than 0 and less than 5")
if (x < 10 or x != 5) and (x > 0 or x < 5):
    print("x is less than 10 or not equal to 5, and x is greater than 0 or less than 5")
if (x < 10 and x == 5) or (x > 0 and x < 5):
    print("x is less than 10 and equal to 5, or x is greater than 0 and less than 5")
if (x < 10 or x == 5) and (x > 0 or x < 5):
    print("x is less than 10 or equal to 5, and x is greater than 0 or less than 5")
if (not x > 10 and x == 5) or (x > 0 and x < 5):
    print("x is not greater than 10 and equal to 5, or x is greater than 0 and less than 5")
if (not x < 10 or x == 5) and (x > 0 or x < 5):
    print("x is not less than 10 or equal to 5, and x is greater than 0 or less than 5")
if (x < 10 and x != 5) or (not x > 0 and x < 5):
    print("x is less than 10 and not equal to 5, or x is not greater than 0 and less than 5")
if (x < 10 or x != 5) and (not x > 0 or x < 5):
    print("x is less than 10 or not equal to 5, and x is not greater than 0 or less than 5")
if (x < 10 and x == 5) or (not x > 0 and x < 5):
    print("x is less than 10 and equal to 5, or x is not greater than 0 and less than 5")
if (x < 10 or x == 5) and (not x > 0 or x < 5):
    print("x is less than 10 or equal to 5, and x is not greater than 0 or less than 5")
if (not x > 10 and x == 5) or (not x > 0 and x < 5):
    print("x is not greater than 10 and equal to 5, or x is not greater than 0 and less than 5")
if (not x < 10 or x == 5) and (not x > 0 or x < 5):
    print("x is not less than 10 or equal to 5, and x is not greater than 0 or less than 5")
# all the conditions that are true will have their blocks executed
# so here, all the conditions except "x is greater than 10" and "x is less than 10 and not equal to 5" will be printed
# also, if none of the conditions are true, nothing will be printed
# unlike if-elif-else, where only one block is executed

print("done with if statements")