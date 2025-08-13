# for adding elemnts in lists you may use
# append -- list_name.append(<new-data>)
# insert -- list_name.insert(<index_num>,<new-data>)
# extend -- lsit_name.extend(<collection_name>)
# extends joins the element present in the collection 

# append()
thislist1 = ["apple", "banana", "cherry"]
thislist1.append("orange")
print(thislist1)

# insert ()
thislist2 = ["apple", "banana", "cherry"]
thislist2.insert(1, "orange")
print(thislist2)

# extend()
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

#can add any iterable
thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)

# we can also add element by indexing
# example
thislist2[5] = "dragon fruite"
