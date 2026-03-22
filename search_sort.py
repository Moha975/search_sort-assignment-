import random

# Generate data
scores = [random.randint(1, 100) for _ in range(10)]
print("Original scores:", scores)

# Sort (simple version)
scores.sort()
print("Sorted scores:", scores)

# Binary search
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# Ask user
print("\nNow searching...")
target = int(input("Enter score to search: "))

result = binary_search(scores, target)

if result != -1:
    print(f"Candidate with score {target} found at rank {result}")
else:
    print("Score not found")