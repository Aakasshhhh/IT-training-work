def allocate_pages():
    # Read the list of book page counts as space-separated values.
    raw_pages = input("Input (space-separated): ").split()

    # Convert the input strings into integers.
    pages = []
    for x in raw_pages:
        pages.append(int(x))

    # Number of students to assign books to.
    m = int(input("M: "))

    # Compute book count, total pages, and largest book size without using built-ins.
    # (This is often required in coding assignments that expect manual calculations.)
    n = 0
    max_p = 0
    total_p = 0
    for p in pages:
        n += 1
        total_p += p
        if p > max_p:
            max_p = p

    # If there are fewer books than students, allocation is impossible.
    if m > n:
        print("Output: -1")
        return

    # Use binary search to find the smallest "maximum pages" value that allows allocation.
    # The lower bound is the largest single book; the upper bound is the sum of all books.
    low, high = max_p, total_p
    ans = total_p

    while low <= high:
        mid = (low + high) // 2
        
        # Greedily allocate books to students such that no one exceeds 'mid' pages.
        students_needed = 1
        current_sum = 0
        for p in pages:
            if current_sum + p > mid:
                students_needed += 1
                current_sum = p
            else:
                current_sum += p
        
        if students_needed <= m:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1

    # Print the minimum possible maximum number of pages assigned to any student.
    print("Output:", ans)

# Run the allocation logic when this script is executed directly.
allocate_pages()