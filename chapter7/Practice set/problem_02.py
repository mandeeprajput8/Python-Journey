# Write a program to greet all the person names stored in a list ‘l’ and which starts with S. 
# l = ["Harry", "Soham", "Sachin", "Rahul"] 

l = ["Harry", "Soham", "Sachin", "Rahul"] 

for name in l:
    # .startswith("") is a built in function in python that fetches SPECIFIED starting char of a string
    if(name.startswith("S")): 
        print(f"Good Afternoon {name}, hope you are doing well.")
