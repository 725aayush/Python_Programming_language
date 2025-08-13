thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]

# another method is to use the get() function
x = thisdict.get("model")

# dictonary are set of keys and there values
# keys are the named variables
# values are their data
x = thisdict.keys()

# adding new elements
thisdict["colour"] = "white"

# similar to keys  we may acces their value 
y = thisdict.values()

# the keys and values are collectively known as items
z= thisdict.items()
