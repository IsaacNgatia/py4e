words = "His e-mail is q-lar@freecodecamp.org"
pieces = words.split()
parts = pieces[3].split('-')
n = parts[1]

# Print the second part after splitting the email username by '-'
print(n)