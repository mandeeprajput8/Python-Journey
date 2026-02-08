# A file contains a word “Donkey” multiple times. You need to write a program 
# which replace this word with ##### by updating the same file.

# specify the word to be replaced
word = "Donkey"

# read the content of the file so that we can overwrite it later
with open("comments_01.txt", "r") as f:
    content = f.read()

# replace the word with req string
censoredContent= content.replace(word, "######")
print("Censored the unwanted word successfully!!")

# write the file with the new contents in it     
with open("comments_01.txt", "w") as f:
    f.write(censoredContent)