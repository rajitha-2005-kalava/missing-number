def find_missing_number(arr, n):
    total = n * (n + 1) // 2
    return total - sum(arr)

# Example
arr = [1, 2, 4, 5, 6]
n = 6
print("Missing number is:", find_missing_number(arr, n))



