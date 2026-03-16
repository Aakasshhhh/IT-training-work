def first_occurence(arr, k):
    for i, value in enumerate(arr):
        if value == k:
            return i
    return -1
arr=[10, 20, 30, 40, 50, 30]
k=30
result=first_occurence(arr, k)
if result != -1:
    print("First occurence at index:", result)
else:
    print("Element not found in the list.")