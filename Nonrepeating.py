string=input("Enter a string:")
for x in string:
    if string.count(x) ==1:
        print("first non repeating character is:", x)
        break
    else:
        print("NO non repeating character found in string")