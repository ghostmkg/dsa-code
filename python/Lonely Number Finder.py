def find_lonely(nums):
    from collections import Counter
    count = Counter(nums)
    lonely = []
    
    for num in nums:
        if count[num] == 1 and count[num - 1] == 0 and count[num + 1] == 0:
            lonely.append(num)
    
    return sorted(lonely)

# Example runs
print(find_lonely([10, 6, 5, 8]))  # Output: [8, 10]
print(find_lonely([1, 3, 5, 3]))   # Output: [1, 5]
print(find_lonely([7, 8, 9, 10]))  # Output: []
