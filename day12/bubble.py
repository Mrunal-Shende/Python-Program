#bubble sort
#Ascending order
arr =[44,34,65,77,90,213,110,75]
print(f"unsorted array",arr)
for i in range(len(arr)):
    for j in range(len(arr)-i-1):
          if arr[j] > arr[j + 1]:
                # Swap if the element found is greater than the next element
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
print("Sorted array:", arr)


#Decending order
arr =[44,34,65,77,90,213,110,75]
print(f"unsorted array",arr)
for i in range(len(arr)):
    for j in range(len(arr)-i-1):
          if arr[j] < arr[j + 1]:
                # Swap if the element found is greater than the next element
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
print("Sorted array:", arr)

#using function
# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j + 1]:
#                 # Swap if the element found is greater than the next element
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]

# # Example usage
# if __name__ == "__main__":
#     data = [64, 34, 25, 12, 22, 11, 90]
#     print("Unsorted array:", data)
#     bubble_sort(data)
#     print("Sorted array:", data)

# Find a peak element in the array
def find_peak(arr):
      n = len(arr)
      for i in range(n):
            left = arr[i-1] if i > 0 else float('-inf')
            right = arr[i+1] if i < n-1 else float('-inf')
            if arr[i] >= left and arr[i] >= right:
                  return i, arr[i]
      return None

# Example usage
if __name__ == "__main__":
      data = [1, 3, 20, 4, 1, 0]
      idx, peak = find_peak(data)
      print(f"Peak element is {peak} at index {idx}")