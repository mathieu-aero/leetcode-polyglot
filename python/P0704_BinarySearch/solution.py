class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """

        left = 0
        right = len(nums) - 1
        searching_target = True
        index = -1

        while left <= right and searching_target:
            mid = left + (right - left) // 2
            if nums[mid] == target:
                index = mid
                searching_target = False
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1

        return index


if __name__ == "__main__":
    sol = Solution()

    # Example 1: target exists in the array
    assert sol.search([-1, 0, 3, 5, 9, 12], 9) == 4, "Failed on target 9 (expected index 4)"

    # Example 2: target does not exist in the array
    assert sol.search([-1, 0, 3, 5, 9, 12], 2) == -1, "Failed on missing target 2 (expected -1)"

    # Edge cases: target at boundaries (first and last elements)
    assert sol.search([-1, 0, 3, 5, 9, 12], -1) == 0, "Failed on first element"
    assert sol.search([-1, 0, 3, 5, 9, 12], 12) == 5, "Failed on last element"

    # Edge cases: single element array
    assert sol.search([5], 5) == 0, "Failed on single element match"
    assert sol.search([5], -5) == -1, "Failed on single element mismatch"

    print("All tests passed successfully!")
