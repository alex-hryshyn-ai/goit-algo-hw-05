def binary_search(arr, x):
    iterations = 0
    low = 0
    high = len(arr) - 1
    mid = 0
 
    while low <= high:
        iterations += 1
        mid = (high + low) // 2
 
        # if x is greater than the middle value, ignore the left half
        if arr[mid] < x:
            low = mid + 1
 
        # if x is less than the middle value, ignore the right half
        elif arr[mid] > x:
            high = mid - 1
 
        # else x is present at position and return the number of iterations and the upper bound
        else:
            return (iterations, arr[high])
 
    # if element is not found
    return (iterations, -1)

arr = [2.5, 3.2, 4.7, 10.3, 15.9, 40.9]
x = 10.3
result = binary_search(arr, x)
if result[1] != -1:
    print(f"Highest closest edge value is {result[1]}")
    print(f"Number of iterations: {result[0]}")
else:
    print("Element is not present in array")
    print(f"Number of iterations: {result[0]}")
