# Write a program to find out whether a file is identical & matches the content of 
# another file.

with open("this.txt") as f:
    content1 = f.read()

with open("this_copy.txt") as f:
    content2 = f.read()

if(content1==content2):
    print("The file is identical and matches the content of another file.")
else:
    print("The content of both files are not identical and are different from each other.")
