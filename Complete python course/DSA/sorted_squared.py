def sorted_squared(array) -> list:
    # write code here.make sure to return desired array

    squared_array = [ele**2 for ele in array]
    squared_array.sort()

    return squared_array


def sorted_squared_optimised(array):
    n = len(array)
    i = 0
    j = n - 1

    k = n - 1
    new_array = [0] * n

    while i <= j:
        if array[i] ** 2 > array[j] ** 2:
            new_array[k] = array[i] ** 2
            i += 1
        else:
            new_array[k] = array[j] ** 2
            j -= 1

        k -= 1

    return new_array


print(sorted_squared_optimised([-4, -1, 2, 3, 10]))
print(reversed(range([-4, -1, 2, 3, 10])))
