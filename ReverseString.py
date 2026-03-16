string = input("Enter a string: ")
reversed_string = ""

length = 0
for x in string:
    length += 1

count = length - 1
while count >= 0:
    reversed_string += string[count]
    count -= 1

print("Reversed string:", reversed_string)
