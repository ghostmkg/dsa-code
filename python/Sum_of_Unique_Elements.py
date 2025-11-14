# Sum_of_Unique_Elements.py

def sumOfUnique(nums):
    freq = {}
    for n in nums:
        freq[n] = freq.get(n, 0) + 1
    
    total = 0
    for key, val in freq.items():
        if val == 1:
            total += key
    return total


# Example usage
if __name__ == "__main__":
    arr = [1, 2, 3, 2]
    print("Input:", arr)
    print("Sum of Unique Elements:", sumOfUnique(arr))
