def quick_sort(arr):
    if len(arr) <= 1:
        return list(arr)

    pivot = arr[0]
    less = []
    equal = []
    greater = []

    for x in arr:
        if x < pivot:
            less.append(x)
        elif x > pivot:
            greater.append(x)
        else:
            equal.append(x)

    return quick_sort(less) + equal + quick_sort(greater)
