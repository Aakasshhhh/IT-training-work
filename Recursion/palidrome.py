def palidrome(s, left, right):
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return palidrome(s, left + 1, right - 1)
if __name__ == "__main__":
    Number =  str(input("Enter a string: "))
    print(palidrome(Number, 0, len(Number) - 1))
