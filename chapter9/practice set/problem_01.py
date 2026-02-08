# Write a program to read the text from a given file ‘poems.txt’ and find out 
# whether it contains the word ‘twinkle’. 

with open("poem.txt", "r") as f:
    content= f.read()
    if("twinkle" in content):
        print("The file contains the word twinkle.")
    else:
        print("The file does not contain the word twinkle.")

# Now what if the question was to check the number of times the word repeats itself in the file?

# word = input("Enter the word you want to check recurrences for: ").lower()

# count= 0
# with open("poem.txt", "r") as f:
#     for line in f:
#         words = line.lower().split() # converts the line/string into list of words
#         # line= "Hello World" --> ['hello', 'world'] #also converts large caps to small caps
#         count+= words.count(word) #increments count by 1 and so on as the word specified 
#         # repeats in the file being read. 

# print(f"{word} appears {count} times.")

'''
NOTE
when u run this program and if u have pasted the poem from the net it will have
punctuations, but python functions does not read punctuations well 
 .split() function will read --> twinkle, twinkle. twinkle!, as one.
so u rewrite the poem without any punctuations to avoid this mistake
'''