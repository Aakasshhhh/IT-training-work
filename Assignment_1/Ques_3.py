def aggressive_cows():
    # Read stall positions as space-separated integers.
    raw_stalls = input("Stalls length(space-separated): ").split()

    # Convert string inputs into an integer list.
    stalls = []
    for x in raw_stalls:
        stalls.append(int(x))

    # Number of cows to place.
    c = int(input("C: "))

    # Since the algorithm depends on sorted stall positions, sort them manually.
    # (This avoids using built-ins like sorted() if the exercise wants manual sorting.)
    n = 0
    for _ in stalls:
        n += 1

    for i in range(n):
        for j in range(0, n - i - 1):
            if stalls[j] > stalls[j+1]:
                stalls[j], stalls[j+1] = stalls[j+1], stalls[j]

    # Binary search range for possible minimum distances between cows.
    low = 1
    high = stalls[n - 1] - stalls[0]
    ans = 0

    # Binary search to find the largest minimum distance between any two cows.
    while low <= high:
        mid = (low + high) // 2

        # Greedily place cows with at least 'mid' distance apart.
        count = 1
        last_pos = stalls[0]
        for i in range(1, n):
            if stalls[i] - last_pos >= mid:
                count += 1
                last_pos = stalls[i]

        # If we can place at least c cows with this spacing, try a larger distance.
        if count >= c:
            ans = mid
            low = mid + 1
        else:
            # Too few cows fit, reduce the distance.
            high = mid - 1

    print("Output:", ans)

# Execute the algorithm when the script is run.
aggressive_cows()