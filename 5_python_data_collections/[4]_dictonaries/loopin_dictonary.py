thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

# loop over complete dictonary
for x in thisdict:
  print(x)

# instead
for x in thisdict:
  print(thisdict[x])

# we can access the keys and values 
# keys()
for x in thisdict.keys():
  print(x)

# values()
for x in thisdict.values():
  print(x)

# for requirement of both
for x, y in thisdict.items():
  print(x, y)

