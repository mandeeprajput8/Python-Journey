#quiz questions
# Quick Quiz: Write a program to print 1 to 50 using a while loop. 
i=0
while i<51:
    print(i)
    i+=1   # same as i= i+1
print("\n")

# Quick Quiz:  Write a program to print the content of a list using while loops. 

l1= ["Apple", "Grapes", False, 1, 21, 30, "Mango", "Banana"]
print("The length of the lsit is",len(l1),"\nSo the 'i' will iterate until it is less than",len(l1))

# Using while loop
print("\n")

i=0 #start hoga from index 0
while (i<len(l1)): #will check whether the starting index is less than the total lenghth of the list or not
    print(l1[i]) #will print the element present at the index 0
    i+=1 #will increment i from 0 to 1 and then repeat the check and execution step again and again.

# Using for loop for lists with range 
print("\n")

for i in range(len(l1)):
    print(l1[i])
print("\n")
# Using for loop for lists without range

for item in l1:
    print(item)    
print("\n")

#printing each character of a string
s= "Mandeep"
for i in s:
    print(i)

print("\n")
#using for loop for tuples and using an else statement with it  
t=(1,2,45,21,89)
for item in t:
    print(item)
else: #will print the following one the for loop has completed its given target
    # this is printed when the loop exhausts! 
    print("We're are now done printing each element inside the tuple.") 
    
   
