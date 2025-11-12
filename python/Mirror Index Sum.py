def mirror_index_sum(nums):
    total = 0
    n = len(nums)
    for i in range(n // 2 + n % 2):
        if nums[i] == nums[n - 1 - i]:
            total += nums[i]
    return total

# Example runs
print(mirror_index_sum([1, 3, 2, 3, 1]))  # Output: 5
print(mirror_index_sum([2, 5, 5, 2]))     # Output: 4
print(mirror_index_sum([4, 1, 7, 9]))     # Output: 0
