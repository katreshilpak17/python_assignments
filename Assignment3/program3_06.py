
print("Enter Data:")
Data = input()
Datatype = type(Data)
Dataid = id(Data)
Size = bytes(Data)

if(type(str)):
    print("Data Type Is String")
elif(type(int)):
    print("Data type is integer")
elif(type(float)):
    print("Data type is float")
elif(type(bool)):
    print("Data type is boolean")
else:
    print("Data type is None")

print("Memory id of Data is:",Dataid)
print("Memory size is:",Size)

#AS the standard reading of the data remains string so each data needs to be type casted 
#and we can use if-else statement for so