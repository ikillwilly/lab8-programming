def search_array(arr, element):
    for i in range(len(arr)):
        if arr[i] == element:
            return i + 1
    return "Элемент не найден"

def sort_array(arr):
    arr = arr.copy()
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def filter_array(arr, cond):
    result = []
    for element in arr:
        if cond(element):
            result.append(element)
    return result