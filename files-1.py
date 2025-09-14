fhand = open('mbox.txt')
for line in fhand:
    line = line.rstrip()
    if not line.startswith('From '): continue
    words = line.split()
    print(words[1])
fhand.close()
# this program reads through the mbox.txt file
# and looks for lines that start with 'From '
# for those lines, it splits the line into words
# and prints the second word (index 1) which is the email address
# the program uses continue to skip lines that do not start with 'From '
# it also uses rstrip to remove any trailing whitespace characters
# at the end of each line
# finally, it closes the file after reading it
# Note: Make sure the 'mbox.txt' file is in the same directory as this script
# otherwise, you will get a FileNotFoundError
# Also, this program assumes that the lines starting with 'From ' have at least two words
# otherwise, you will get an IndexError
# You can add error handling to manage such cases if needed
# Example content of mbox.txt:
# From: stephen.marquard@uct.ac.za
# From: louis@media.berkeley.edu
# From: zqian@umich.edu
# Output will be:
# stephen.marquard@uct.ac.za
# louis@media.berkeley.edu
# zqian@umich.edu
# and so on for each line starting with 'From '
# End of program
