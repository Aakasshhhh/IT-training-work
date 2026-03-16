num = int(input("Enter number: "))

i = 2
count = 0

while i < num:
    if num % i == 0:
        count = 1
    i = i + 1

if count == 0 and num > 1:
    print("It is a prime number")
else:
    print("It is not a prime number")

