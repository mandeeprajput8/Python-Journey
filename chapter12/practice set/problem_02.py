#  Write a program to print third, fifth and seventh element from a list using enumerate 
# function. 

myList = [12,34,124,65,2,5,54,143,24,4,24,23]

# we have to print the 3rd 5th and 7th item , but the indexing in list is starts from 0 , so we will decrease 1 number while printting the req items
# so in originality the numbers we want to print is at index 2 4 6


for index,myList in enumerate(myList):
    if index == 2 or index == 4 or index==6:
        print(f"Index nos {index}-->Element: {myList}")