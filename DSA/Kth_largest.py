#to find the kth smallest/largest element in an array using O(k*N)
def selection_sort(arr):
    n = len(arr)
    for i in range (n):
        min_index = i
        for j in range (i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr
arr = [25,23,54,11,26,14,56,54]
sorted_arr = selection_sort(arr)
print("Kth smallest element is:", sorted_arr[0])
print("kth largest element is:", sorted_arr[-1])
print("sorted array is:", sorted_arr)