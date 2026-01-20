
# binary search implementation
list = [2, 3, 4, 5, 24, 6, 9]
list.sort()  
print(list)
target = 9
low = 0
high = len(list) - 1
found = False

while low <= high:
    mid = (low + high) // 2
    if list[mid] == target:
        print(f"Target {target} found at index {mid}")
        found = True
        break
    elif target < list[mid]:
        high = mid - 1
    else:
        low = mid + 1

    if not found:
        print(f"Target {target} not found in the list.")
