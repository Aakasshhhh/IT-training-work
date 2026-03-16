arr = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
k = int(input("enter the element to search:"))

def linear_search(arr, key):
    for i, value in enumerate(arr):
        if value == key:
            return i
    return -1

result = linear_search(arr, k)
if result == -1:
    print("its not found in the list")
else:
    print("element is found at index:", result)