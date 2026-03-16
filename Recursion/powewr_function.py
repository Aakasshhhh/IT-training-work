def power(base, expression):
    if expression == 0:
        return 1
    return base * power(base, expression - 1)
if __name__ == "__main__":
    Base=int(input("Enter the base: "))
    Expression=int(input("Enter the expression: "))
    print(power(Base, Expression))