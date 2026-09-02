def find_tuple(N):
    # Initialize an empty list to store the subsets
    subsets = []

    # Iterate over the integers from 1 to N
    for i in range(1, N + 1):
        # Check if the current integer is already in a subset
        found = False
        for subset in subsets:
            if i in subset:
                found = True
                break

        # If the current integer is not in a subset, create a new subset with the current integer
        if not found:
            subsets.append([i])

    # Check if the number of subsets is equal to N
    if len(subsets) != N:
        return "No"

    # Check if each integer is in exactly two subsets
    for i in range(1, N + 1):
        count = 0
        for subset in subsets:
            if i in subset:
                count += 1
        if count != 2:
            return "No"

    # Check if any two subsets have exactly one element in common
    for i in range(len(subsets)):
        for j in range(i + 1, len(subsets)):
            common_elements = set(subsets[i]).intersection(subsets[j])
            if len(common_elements) != 1:
                return "No"

    # If all conditions are satisfied, return the tuple of subsets
    return "Yes\n" + "\n".join(str(len(subset)) + " " + " ".join(map(str, subset)) for subset in subsets)
