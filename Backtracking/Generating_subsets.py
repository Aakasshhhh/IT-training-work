#susbsets of [ 1, 2, 3 ] in an array
def backtrack(start, current_path):
    result.append(list(current_path))
    for i in range(start, len(nums)):
        current_path.append(nums[i])
        backtrack(i + 1, current_path)
        current_path.pop()
if __name__ == "__main__":
    nums = [1, 2, 3]
    result = []
    backtrack(0, [])
    print(result)