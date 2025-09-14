smallest = None
print("Before: ", smallest)

for itervar in [3, 7, 2, 24, 84, 4, 9, 20]:
    if(smallest is None or smallest < itervar):
        smallest = itervar
        break
    print("Loop: ", itervar, smallest)
# Initialize the variable 'smallest' to None to indicate no value has been found yet
smallest = None
print("Before: ", smallest)

# Loop through each number in the list
for itervar in [3, 7, 2, 24, 84, 4, 9, 20]:
    # If 'smallest' is None or the current number is greater than 'smallest'
    if(smallest is None or smallest < itervar):
        smallest = itervar  # Update 'smallest' to the current number
        break  # Exit the loop after finding the first (or largest so far) number
    print("Loop: ", itervar, smallest)  # Print the current iteration's values

print("Smallest: ", smallest)  # Print the final value of 'smallest'