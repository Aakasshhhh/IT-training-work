def search_rotated():
    # Ask the user to enter a rotated sorted array and a target value to search for.
    # A rotated array is a sorted array that has been shifted (e.g., [4,5,6,1,2,3]).
    raw_input = input("Input, rotated sorted array (space-separated): ").split()

    # Convert the user input strings into actual integers.
    nums = []
    for x in raw_input:
        nums.append(int(x))

    # Read the target element we want to locate in the array.
    target = int(input("Enter target value: "))
    
    # Calculate the length of the array without using len().
    # Some exercises mandate manually computing the size.
    n = 0
    for _ in nums:
        n += 1

    # Initialize the binary search bounds.
    low, high = 0, n - 1
    result = -1  # Sentinel value meaning "not found".

    # Standard binary search loop, adjusted for rotated arrays.
    while low <= high:
        mid = (low + high) // 2

        # If the middle element matches the target, we are done.
        if nums[mid] == target:
            result = mid
            break

        # Figure out which side of the current range is properly ordered.
        # In a rotated sorted array, one of the halves must be in sorted order.
        if nums[low] <= nums[mid]:
            # Left half is sorted.
            if nums[low] <= target < nums[mid]:
                # Target is in the sorted left half.
                high = mid - 1
            else:
                # Target is not in the sorted left half, search right.
                low = mid + 1
        else:
            # Right half is sorted.
            if nums[mid] < target <= nums[high]:
                # Target is in the sorted right half.
                low = mid + 1
            else:
                # Target is not in the sorted right half, search left.
                high = mid - 1

    # Print the index if found, otherwise -1.
    print("Output:", result)

search_rotated()