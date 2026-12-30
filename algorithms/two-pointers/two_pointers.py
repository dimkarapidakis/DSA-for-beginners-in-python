# Two Pointers


# Pattern 1: from both ends (the list must be sorted)
def pair_with_sum(nums, target):
    left = 0
    right = len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


# Pattern 2: slow and fast (the list must be sorted)
def remove_duplicates(nums):
    if len(nums) == 0:
        return nums
    slow = 1
    for fast in range(1, len(nums)):
        if nums[fast] != nums[fast-1]:
            nums[slow] = nums[fast]
            slow += 1
    return nums[:slow]


# ---- example ----

if __name__ == "__main__":
    print("indices with sum 7: ", pair_with_sum([1, 3, 4, 6, 9], 7))
    print("indices with sum 99:", pair_with_sum([1, 3, 4, 6, 9], 99))
    print("without duplicates: ", remove_duplicates([1, 1, 2, 2, 3]))
