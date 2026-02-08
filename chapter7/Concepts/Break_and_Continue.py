#using break statement to abruptly stop the loop when i reaches the element 10
for i in range(1,16):
    if (i==10):
        break  #exit the loop right now 
    print(i)
print("\n")

#using continue statement to skip the number 10 in the loop
for i in range(1,21):
    if (i==10): #skip the iteration when i is 10 and then apart from it print all other elem
        continue
    print(i) #print the other elem

#using the pass statement 

for i in range(1,10000):
    pass    #humne basically future ke liye ye code rkh rkha h ...we dont know what to do with it, but we will
# do something with it in the future. 