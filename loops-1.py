# Example: Counting numbers and checking if they are even or odd
num = 1

while num <= 5:  # loop will run as long as num <= 5
    if num % 2 == 0:   # check if number is even
        print(num, "is even")
    else:              # if not even, it's odd
        print(num, "is odd")
    
    num += 1  # increase num to avoid infinite loop