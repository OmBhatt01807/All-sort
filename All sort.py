#insertion sort

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
arr = [5, 3, 8, 1, 2]
insertion_sort(arr)
print("Insertion Sort:", arr)


#bubble sort

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

arr = [5, 3, 8, 1, 2]
bubble_sort(arr)
print("Bubble Sort:", arr)

#selection sort

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

arr = [5, 3, 8, 1, 2]
selection_sort(arr)
print("Selection Sort:", arr)


#counting sort

def counting_sort(arr):
    if not arr:
        return

    max_val = max(arr)
    count = [0] * (max_val + 1)

    for num in arr:
        count[num] += 1

    i = 0
    for num in range(len(count)):
        while count[num] > 0:
            arr[i] = num
            i += 1
            count[num] -= 1

# Example
arr = [4, 2, 2, 8, 3, 3, 1]
counting_sort(arr)
print("Counting Sort:", arr)


#quick sort
def partition(arr, low, high):
    pivot = arr[high]
    pIndex = low
    for j in range(low, high):
        if arr[j] <= pivot:
            arr[pIndex], arr[j] = arr[j], arr[pIndex]
            pIndex=pIndex+1
    arr[pIndex], arr[high] = arr[high], arr[pIndex]
    return pIndex

def quicksort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quicksort(arr, low, pi - 1)
        quicksort(arr, pi+1, high)

arr=[10,7,1,8,9,6,5]
low=0
high=len(arr)-1
quicksort(arr, low, high)
print(arr)
