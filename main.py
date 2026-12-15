from arrays import search_array, sort_array, filter_array

numbers = [7, 3, 9, 1, 5, 8]
print(search_array(numbers, 9))
print(sort_array(numbers))
print(filter_array(numbers, lambda x: x > 5))