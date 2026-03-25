def selection_sort(arr):
    n = len(arr)

    for i in range (n):
        min_index = i

        for j in range(i + 1,n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr [i] , arr [min_index] = arr [min_index] , arr[i]
    
    return arr

arr = [45,69,887,44,85,12,11,14,5,65,12,36,44,58,96,44]
print(selection_sort(arr))