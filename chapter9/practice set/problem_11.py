# Write a python program to rename a file to “renamed_by_ python.txt. 

'''the classic of solving this problem is to read the contents of the old file and simply create another file with the same content and renaming the new file by opening it in read mode and then deleting the old file

BUT we can also use the os module of python to delete the old file or the sh util module as well but we will see it some other time.'''

with open("poem.txt") as f:
    content = f.read()
with open("poem_renamed_by_python.txt", "w") as f:
    f.write(content)
    