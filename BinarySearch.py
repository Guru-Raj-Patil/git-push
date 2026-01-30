def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]

        if guess == target:
            return mid
        
        if guess > target:
            high = mid - 1
        
        else:
            low = mid + 1

    return -1

my_list = [1, 3, 5, 7, 9, 11, 13]
target_value = 7

result = binary_search(my_list, target_value)

if result != -1:
    print(f"Element found at index: {result}")
else:
    print("Element not found")