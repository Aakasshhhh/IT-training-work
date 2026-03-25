#can you modify selection sort to make it make it stable? Hint: instead of swapping directly, shifting elements
def selection():
    n = len(arr)

    for i in range (n):
        nxt_min_index = i

        for j in range(i + 1,n):
            if arr[j] < arr[nxt_min_index]:
                nxt_min_index = j

        key = arr[nxt_min_index]
        while nxt_min_index > i:
            arr[nxt_min_index] = arr[nxt_min_index - 1]
            nxt_min_index -= 1
        arr[i] = key
    
    return arr 
arr = [45,69,887,44,85,12,11,14,5,65,12,36,44,58,96,44]
print(selection())