# practice set, SET related questions

#2 write a program to input eight numbers from the user and display all the unique numbers(once)
 
l=[]
for i in range(1,9):
    num= int(input(f"Enter number{i}: "))
    l.append(num) #appends the nos entered by the user into the empty list 'l'
print(set(list(l))) #set(list(l))-->converts the list 'l' into a set and removes any duplicate values, if any
#read the above command from inside and then out, like, list(l) is getting converted to set.

#3 can we have a set with 18(int) and '18'(string) as a value in it.
s={1,8,20,19,18,'18'}
print(s) #it reads both, 18 as an integer and as a string as well.
print(type(s))

#4 wht will be the length of the following set f:
# f= set()
# f.add(20)
# f.add(20.0)
# f.add('20')

f= set()
f.add(20)
f.add(20.0)
f.add('20')
print("Set f is: ",f)
print("Length of the set is: ", len(f))
#in this particular scenario 20 and 20.0 are int and float respectively but represent the same numeric datatype
#so they will be treated the same, if the float 20 was to be 20.05 then it wouldve been stored in the set
#and '20' is of a string datatype and the set property treats it as a differnt element and thus stores it in the
#set

#5 p={} what is the type of p?
p={}
print("The type of p is: ",type(p))



#9 can you change the values in a list which is contained in the set u?

u= {8,7,12,"Mandeep",[1,2]} #you CANNOT add a list inside a SET
#all elements in a set should be immutable and hashable 
#there is a list in the set u and list are mutable and not hashable.

u[2]=20 #set is undindexed. you cannot index a set.
#we cannot change the values in a set as set is immutable and it will throw an error
# Error-->   File "d:\College Coding\PYTHON\Chapter5\SET Qs 2,3,4,5 and 9.py", line 42, in <module>
#     u= {8,7,12,"Mandeep",[1,2]}
#        ^^^^^^^^^^^^^^^^^^^^^^^^
# TypeError: unhashable type: 'list'      
print(u)