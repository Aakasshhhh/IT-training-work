def reverse_number(n, rev):
    if n == 0:
        return rev
    digit = n % 10
    rev = rev * 10 + digit
    return reverse_number(n // 10, rev)

if __name__ == "__main__":
    num = int(input("Enter a number: "))
    result = reverse_number(num, 0)
    print("Reverse of the number is: ", result)