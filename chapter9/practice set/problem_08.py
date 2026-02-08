# Write a program to make a copy of a text file “this. txt” 

# read the contents of the original file 

with open("this.txt") as f:
    content = f.read()

# open a file with a different name and open it in write mode and then write the contents of the orignal file to this dummy or copy file

with open("this_copy.txt", "w") as f:
    f.write(content)