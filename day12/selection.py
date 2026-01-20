# Selection sort implementation

arr = [22,87,29,80,54,78,100,61,45]
print(f"Unsorted array :{arr}")
n = (len(arr))

for i in range(0, n):
    min_indx = i
    for j in range(i+1, n):
        if arr[j] < arr[min_indx]:
            min_indx = j
    arr[i], arr[min_indx] = arr[min_indx], arr[i]
print(f"Sorted array  :{arr}")



        