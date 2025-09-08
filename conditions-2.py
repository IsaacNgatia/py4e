#  MULTI-WAY
x = 30
if x < 10:
    print("x is less than 10")
elif x > 10:
    print("x is greater than 10")
elif x <= 5:
    print("x is less than or equal to 5")
elif x >= 5:
    print("x is greater than or equal to 5")
elif x == 5:
    print("x is equal to 5")
elif x != 5:
    print("x is not equal to 5")
elif x < 10 and x != 5:
    print("x is less than 10 and not equal to 5")
elif x < 10 or x != 5:
    print("x is less than 10 or not equal to 5")
elif not x > 10:
    print("x is not greater than 10")
elif not x < 10:
    print("x is not less than 10")
elif x < 10 and x == 5:
    print("x is less than 10 and equal to 5")
elif x < 10 or x == 5:
    print("x is less than 10 or equal to 5")
elif not x > 10 and x == 5:
    print("x is not greater than 10 and equal to 5")
elif not x < 10 or x == 5:
    print("x is not less than 10 or equal to 5")
elif (x < 10 and x != 5) or (x > 0 and x < 5):
    print("x is less than 10 and not equal to 5, or x is greater than 0 and less than 5")
elif (x < 10 or x != 5) and (x > 0 or x < 5):
    print("x is less than 10 or not equal to 5, and x is greater than 0 or less than 5")
elif (x < 10 and x == 5) or (x > 0 and x < 5):
    print("x is less than 10 and equal to 5, or x is greater than 0 and less than 5")
elif (x < 10 or x == 5) and (x > 0 or x < 5):
    print("x is less than 10 or equal to 5, and x is greater than 0 or less than 5")
elif (not x > 10 and x == 5) or (x > 0 and x < 5):
    print("x is not greater than 10 and equal to 5, or x is greater than 0 and less than 5")
elif (not x < 10 or x == 5) and (x > 0 or x < 5):
    print("x is not less than 10 or equal to 5, and x is greater than 0 or less than 5")
elif (x < 10 and x != 5) or (not x > 0 and x < 5):
    print("x is less than 10 and not equal to 5, or x is not greater than 0 and less than 5")
elif (x < 10 or x != 5) and (not x > 0 or x < 5):
    print("x is less than 10 or not equal to 5, and x is not greater than 0 or less than 5")
elif (x < 10 and x == 5) or (not x > 0 and x < 5):
    print("x is less than 10 and equal to 5, or x is not greater than 0 and less than 5")
elif (x < 10 or x == 5) and (not x > 0 or x < 5):
    print("x is less than 10 or equal to 5, and x is not greater than 0 or less than 5")
elif (not x > 10 and x == 5) or (not x > 0 and x < 5):
    print("x is not greater than 10 and equal to 5, or x is not greater than 0 and less than 5")
elif (not x < 10 or x == 5) and (not x > 0 or x < 5):
    print("x is not less than 10 or equal to 5, and x is not greater than 0 or less than 5")
else:
    print("none of the conditions were true")
# only the first true condition's block is executed
# so here, only "x is greater than 10" is printed
# and the rest are skipped
# also, if none of the conditions are true, the else block is executed
# and "none of the conditions were true" is printed
# only one print statement is executed
# MULTI-WAY
print("done")

# TRY EXCEPT
temp = "5 degrees"
cel = 0
try:
    fahr = float(temp)
    cel = (fahr - 32.0) * 5.0 / 9.0
except ValueError:
    print("Invalid temperature")
print(cel)