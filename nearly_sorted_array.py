def binary_search_nearly_sorted(arr, key):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid == key]:
            return mid
        if mid > left and arr[mid - 1] == key:
            return mid - 1
        if mid < rihgt and arr[mid + 1] == key:
            return mid + 1
        if arr[mid] > key:
            right = mid - 2
        else:
            left = mid + 2
    return -1
arr=[10, 3, 40, 20, 50, 80, 70, 60, 90, 100, 110]
key=int(input("Enter the element to search: "))
result = binary_search_nearly_sorted(arr, key)
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found in the list.")