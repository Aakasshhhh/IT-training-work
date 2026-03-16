#peak elemnt using binary search
def find_peak(arr, low, high, n):
    mid = (low + high) // 2

    # Check if mid is peak
    if ((mid == 0 or arr[mid-1] <= arr[mid]) and 
        (mid == n-1 or arr[mid+1] <= arr[mid])):
        return mid

    # If left neighbor is greater
    elif mid > 0 and arr[mid-1] > arr[mid]:
        return find_peak(arr, low, mid-1, n)

    # Else move right
    else:
        return find_peak(arr, mid+1, high, n)


arr = [1, 3, 20, 4, 1, 0]
n = len(arr)

peak_index = find_peak(arr, 0, n-1, n)

print("Peak element:", arr[peak_index])