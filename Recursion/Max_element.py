# Find the maximum element using recursion
def max_element(arr, n):
    if n == 1:
        return arr[0]
    
    max_of_rest = max_element(arr, n - 1)
    if arr[n-1] > max_of_rest:
        return arr[n-1]
    else:
        return max_of_rest
    
if __name__ == "__main__":
    arr= [int(x) for x in input("Enter the elements of the array separated by space: ").split()]
    n = len(arr)
    print("Maximum element in the array is: ", max_element(arr, n))