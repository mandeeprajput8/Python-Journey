#3 can we have a set with 18(int) and '18'(string) as a value in it.
# s={1,8,20,19,18,'18'}
# print(s) #it reads both, 18 as an integer and as a string as well.
# print(type(s))

# #4 wht will be the length of the following set f:
# # f= set()
# # f.add(20)
# # f.add(20.0)
# # f.add('20')

# f= set()
# f.add(20)
# f.add(20.0)
# f.add('20')
# print("Set f is: ",f)
# print("Length of the set is: ", len(f))
# #in this particular scenario 20 and 20.0 are int and float respectively but represent the same numeric datatype
# #so they will be treated the same, if the float 20 was to be 20.05 then it wouldve been stored in the set
# #and '20' is of a string datatype and the set property treats it as a differnt element and thus stores it in the
# #set

# #5 p={} what is the type of p?
# p={}
# print("The type of p is: ",type(p))