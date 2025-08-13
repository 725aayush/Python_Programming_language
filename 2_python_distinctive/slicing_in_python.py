# slicing mean the accesing the sequence of attriubutes 

myl = [2,3,6,7,9,0]
# now using slicing we can access the sub-list from the list created
print(myl[0:4]) # it provide elements from 0 to 3rd index 

print(myl[:5]) # it provide elements upto 4th index

print(myl[2:5])

# here you can also access the element from the last position 
print(myl[-1]) # 0 

# you can access the elements with steps in index
print(myl[0:7:2]) # [2,6,9]

# you can also print revere of list using slicing
print(myl[::-1]) # [0,9,7,6,3,2]

# complete list
print(myl[:]) # [2,3,,6,7,9,0]

# we can perform the sticling operation on other collections in python
# you may use it in strings , arrays , dataframes, dictonaries , sets and tuples
string = "metamorphism"
print(string[0:4]) # 'meta'
print(string[::-1]) # 'mishpromatem'
