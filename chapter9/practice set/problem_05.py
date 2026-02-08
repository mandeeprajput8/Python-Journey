# Repeat program 4 for a list of such words to be censored.

'''Now in this case rather than specifying only 1 word we will specify a list of words'''
words = ["Donkey", "bad", "hell"]

# read the content of the file so that we can overwrite it later
with open("comments_02.txt", "r") as f:
    content = f.read()

# replace the word with req string
for word in words: #for the word in words, update the content by replacing to #
    content = content.replace(word, "#" * len(word))
print("Censored the unwanted word successfully!!")

# write the file with the new contents in it     
with open("comments_02.txt", "w") as f:
    f.write(content)