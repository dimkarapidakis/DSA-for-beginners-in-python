# Binary Search


def binary_search(nums, target):
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        print("left", left, "right", right, "-> check", nums[mid])
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# ---- example ----

if __name__ == "__main__":
    numbers = [4, 8, 15, 16, 23, 42]
    print("23 is at index", binary_search(numbers, 23))
    print("5 is at index", binary_search(numbers, 5))
