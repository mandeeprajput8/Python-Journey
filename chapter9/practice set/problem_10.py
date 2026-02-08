#  Write a program to wipe out the content of a file using python.

# simply open file in write mode and use the .write() function and put blank quotes in it 

with open("gibberish.txt", "w") as f:
    f.write("")
print("The contents of the file has successfully been wiped out!!")