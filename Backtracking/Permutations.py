# Find all orderings (permutations) of a given array of numbers
# This function uses backtracking to generate all possible arrangements of the input array
# Time Complexity: O(n!) where n is the length of the array
# Space Complexity: O(n) for the recursion stack, plus O(n * n!) for storing all permutations
def permutations(arr, path):
    # Base case: if the path length equals the array length, we've found a complete permutation
    # Add a copy of the current path to the result list
    if len(arr) == len(path):
        result.append(list(path))
        return

    # Iterate through each element in the array
    for i in range(len(arr)):
        # Skip if the current element is already in the path (to avoid duplicates in this permutation)
        # This ensures we don't use the same number twice in a single permutation
        if arr[i] in path:
            continue

        # Include the current element in the path
        path.append(arr[i])

        # Recursively generate permutations with the updated path
        permutations(arr, path)

        # Backtrack: remove the last added element to try the next possibility
        # This allows us to explore other branches of the decision tree
        path.pop()

# Main execution block
if __name__ == "__main__":
    # Example input array
    arr = [1, 2, 3]

    # List to store all generated permutations
    result = []

    # Start the backtracking process with an empty path
    permutations(arr, [])

    # Print all permutations
    print(result)