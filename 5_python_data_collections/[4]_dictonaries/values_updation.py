thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

# [1] cahnging item values
thisdict["year"] = 2018

# using update()
thisdict.update({"year": 2020})

# [2] adding new items
thisdict["color"] = "red"
print(thisdict)

# using update
thisdict.update({"color": "red"})

# [3] removing items from dictonarie
# using pop()
thisdict.pop("model")
print(thisdict)

# using popitem()
thisdict.popitem()
print(thisdict)

# using del
del thisdict["model"]

# if key not mentioned it will delete the dictonary completely
# for making the dictonary empty we amy use
thisdict.clear()

# copying dictonary
mydict = thisdict.copy()
print(mydict)

# may use instead
mydict = dict(thisdict)
print(mydict)
