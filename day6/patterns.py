# Pattern 1 - Right Triangle
print("Right Triangle:")
for i in range(1, 6):
    for j in range(1, i+1):
        print("*", end=" ")
    print()

# Pattern 2 - Inverted Triangle
print("\nInverted Triangle:")
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# Pattern 3 - Square Grid
print("\nSquare Grid:")
for i in range(1, 6):
    for j in range(1, 6):
        print("*", end=" ")
    print()

# Pattern 4 - Number Triangle
print("\nNumber Triangle:")
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

# Pattern 5 - Pyramid
print("\nPyramid:")
n = 5
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")
    for j in range(2 * i + 1):
        print("*", end=" ")
    print()

# 2D Matrix Traversal
print("\nMatrix Traversal:")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()

# Matrix Transpose
print("\nMatrix Transpose:")
transpose = [[matrix[j][i] for j in range(3)] for i in range(3)]
for row in transpose:
    for value in row:
        print(value, end=" ")
    print()

# Linear Search
print("\nLinear Search:")
arr = [1, 4, 9, 3, 5, 2, 10, 11, 12]
target = int(input("Enter target value: "))
for i in range(len(arr)):
    if arr[i] == target:
        print(f"Found {target} at index {i}")
        break
else:
    print(f"{target} not found.")

# Bubble Sort
print("\nBubble Sort:")
arr = [64, 34, 25, 12, 22, 11, 90]
n = len(arr)
for i in range(n-1):
    for j in range(n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print("Sorted:", arr)

# Prime Sieve
print("\nPrime Numbers up to 50:")
sieve = [True] * 51
sieve[0] = sieve[1] = False
for i in range(2, 51):
    if sieve[i]:
        for j in range(i*2, 51, i):
            sieve[j] = False
primes = [i for i in range(51) if sieve[i]]
print(primes)