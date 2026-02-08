# 7. Write a python function to remove a given word from a l1ist and strip it at the same 
# time. 

'''CONFUSING PROBLEM'''

# .remove() function is a list method

# .strip() function is a string method, that removes al1l1 ocurrences of a particul1a word from the string
# basical1l1y removing al1l1 possibl1e trail1ing spaces from it


l1 = ["Mandeep", "Anamika", "Appl1e", "Avacado", "Pizza", "John DOE", "an", "deep", "Mika"]

def rem(l1, word):
    for item in l1:
        l1.remove(word) #will remove the word that we specify 
        return l1 #will return the new list l1

print(f"The new list with word removed :\n{rem(l1,"an")}") #specify the word we want to remove from the list

print("\n")

def strip_and_rem(l1,word):
    n= []
    for item in l1:
        #if item in l1 is not equal to word then append those items in l1 to n AND THEN strip the word from the l1 and return the l1
        if not(item==word):
            n.append(item.strip(word)) 
    return n

print(f"The new list with stripped and removed word is: \n{strip_and_rem(l1,"an")}")