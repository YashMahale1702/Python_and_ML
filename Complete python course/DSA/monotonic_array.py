def monotonic_array(array):
    # write code here
    increase = True
    decrease = True

    # increase
    for i in range(len(array) - 1):
        if array[i] > array[i + 1]:
            increase = False
            break

    if not increase:
        # decrease
        for i in range(len(array) - 1):
            if array[i] < array[i + 1]:
                decrease = False
                break

    return True if increase or decrease else False


def monotonic_array_optimised(array):
    increase, decrease = True, True

    for k in range(len(array) - 1):
        # not increasing (increasing >= -> True, non-increasing < -> False)
        if array[k] > array[k + 1]:
            increase = False

        # not decreasing (decreasing >= -> True, non-decreasing < -> False)
        if array[k] < array[k + 1]:
            decrease = False

        if not increase and not decrease:
            return False

    return True


print(monotonic_array_optimised([5, 4, 3, 2, 1]))
