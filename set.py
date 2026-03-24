s={1,2,3,4}
print("Original set:",s)
print("Set elements:")
for item in s:
    print(item)
s.add(8)
s.remove(2)
print("Updated Set:",s)
del s
print("Set deleted successfully")
