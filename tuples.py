tup=(10,20,30,40)
print("original Tuple:",tup)
print("Access element:",tup[1])
tup=list(tup)
tup.append (50)
tup=tuple(tup)
print ("Updated Tuple:",tup)
del tup
print("Tuple deleted successfully")
