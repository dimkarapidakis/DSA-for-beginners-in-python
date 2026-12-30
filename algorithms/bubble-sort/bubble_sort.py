# Bubble Sort


def bubble_sort(nums):
    n = len(nums)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                swapped = True
        print("after pass", i+1, nums)
        if not swapped:
            break
    return nums


# ---- example ----

if __name__ == "__main__":
    print("sorted:", bubble_sort([5, 1, 4, 2]))
