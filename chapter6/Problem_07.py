# Write a program to find out whether a given post is talking about 'Mandeep' or not. 

keyword= "Mandeep" # always remember PYTHON IS A CASE-SENSITIVE LANGUAGE.   
post= input("\n\nEnter your post: ")

#using "in" keyword to check the value of the string in the post entered by the user.

# .lower() function will convert both, the string keyword and the postt entered by the user into lowercase 
# and will check for all occurences for the keyword in the post, this becomes necessary becoz in the entire
# post there might be chances where the keyword might be repeated a number of times and in multiple forms
# all caps, all lower or alternate capital characterss whatever,
#  so by converted the post and the keyword to lowercase the program will work REALLY EFFICIENTLY!
if(keyword.lower() in post.lower()):
    print("\nThe post mentions the name 'Mandeep' and is refering to him in some context. ")
else:
    print("The post doesn't contain the name 'Mandeep' anywhere.")

# sample post: Mandeep is a billionare and a phylanthrapist and is helping to make the world a better place by 
# using his business and data scientist mind set and his company is reaching greater heights each year 
