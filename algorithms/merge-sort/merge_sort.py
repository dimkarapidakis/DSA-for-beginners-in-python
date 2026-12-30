# Merge Sort


def merge_sort(nums):
    # base case: 0 or 1 elements are already sorted
    if len(nums) <= 1:
        return nums

    # split and sort each half
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])

    # merge the two sorted halves
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result = result + left[i:] + right[j:]

    print("merge", left, "+", right, "=", result)
    return result


# ---- example ----

if __name__ == "__main__":
    print("sorted:", merge_sort([5, 2, 8, 1]))
