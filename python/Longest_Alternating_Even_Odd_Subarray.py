# Longest_Alternating_Even_Odd_Subarray.py

def longestAlternatingEvenOdd(arr):
    if not arr:
        return 0

    max_len = 1
    curr_len = 1

    for i in range(1, len(arr)):
        # Check alternating condition:
        if (arr[i] % 2) != (arr[i-1] % 2):
            curr_len += 1
            max_len = max(max_len, curr_len)
        else:
            curr_len = 1
    
    return max_len


# Example usage:
if __name__ == "__main__":
    nums = [3, 2, 5, 4, 7]
    print("Input:", nums)
    print("Longest Alternating Even-Odd Subarray Length:", longestAlternatingEvenOdd(nums))
