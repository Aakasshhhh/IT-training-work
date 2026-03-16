arr=[10,20,30,40,50,60]
k=30

def binary_search(arr, k):
    left, right=0,len(arr)-1
    while left<=right:
        mid=(left+right)//2
        if arr[mid]==k:
            return mid
        elif arr[mid]<k:
            left=mid+1
        else:
            right=mid-1
    return -1
result=binary_search(arr, k)
if result != -1:
    print(f"Element found at index: {result}")
else:
    print("Element not found in the list.")