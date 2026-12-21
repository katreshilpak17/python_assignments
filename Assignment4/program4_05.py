s = "Python"
print(type(s))
print(id(s))
s = s + "3"
print(type(s))
print(id(s))

#there is change in the id due to string is immutable due to this 
#it treated as a new object may be datatype must be same but treated differently 