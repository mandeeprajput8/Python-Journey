#  list comprehension basically allows you to create lists based on existing list using conditons or loops reducing the line of codes drastically

'''AAM ZINDAGI'''
myList = [12,5,42,54,24,20]

# squaredList = []
# for item in myList:
#     squaredList.append(item*item)
# print(f"The squared list for\n {myList}\n is\n {squaredList}")

'''MENTOZ ZINDAGI WITH LIST COMPREHENSIONS'''
squaredList = [i*i for i in myList] # creates a list of results in which it runs i*i for every i in myList
print(f"The squared list for\n {myList}\n is\n {squaredList}")