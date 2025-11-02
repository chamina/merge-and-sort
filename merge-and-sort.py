def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    return merge(left_sorted, right_sorted)


def merge(left, right):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


small_mixed = [3, 0, -2, 7, 4, -5, 0]
sorted_arr = merge_sort(small_mixed)
print("Sorted array:", sorted_arr)

contains_duplicates = [5, 1, 3, 3, 2, 5, 1]
sorted_arr = merge_sort(contains_duplicates)
print("Sorted array:", sorted_arr)

already_sorted = [-4, -1, 0, 2, 6, 9]
sorted_arr = merge_sort(already_sorted)
print("Sorted array:", sorted_arr)

reverse_sorted = [-4, -1, 0, 2, 6, 9]
sorted_arr = merge_sort(reverse_sorted)
print("Sorted array:", sorted_arr)

zeros_and_negatives_heavy = [0, 0, -1, -1, -3, 0, 2]
sorted_arr = merge_sort(zeros_and_negatives_heavy)
print("Sorted array:", sorted_arr)

large_random_set = [12, -8, 4, 0, 19, 7, -3, 7, 2, -10, 5, 5, 14, 0, -1, 9, 3,
                    -6, 8, 11]
sorted_arr = merge_sort(large_random_set)
print("Sorted array:", sorted_arr)
