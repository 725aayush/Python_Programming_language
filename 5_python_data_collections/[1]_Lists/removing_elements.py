# we can remove the list elements via 
# remove -- list_name.remove(<element_name>)
# pop -- list_name.pop(<element_index>) if none it will remove the last element
# del -- del list_name[index]
# clear -- list.clear() the list become empty
 
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)

# If there are more than one item with the specified value, 
# # the remove() method removes the first occurrence:
thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")
print(thislist)

# using pop
thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(thislist)

# using del
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)

thislist = ["apple", "banana", "cherry"]
del thislist #delete the lsit completely

thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist) # the list becomes empty