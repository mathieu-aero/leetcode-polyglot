class Solution(object):

    def is_increasing(self, nums, i, j):
        if nums[i] < nums[j]:
            return True
        else:
            return False

    def is_decreasing(self, nums, i, j):
        if nums[i] > nums[j]:
            return True
        else:
            return False

    def isMonotonic(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        i = 0
        j = i + 1

        max_range = len(nums) - 1

        still_monotone = True
        direction = "unknown"

        while i < max_range and still_monotone:
            if self.is_increasing(nums, i, j):
                if direction == "unknown":
                    direction = "Up"
                elif direction == "Down":
                    still_monotone = False
            elif self.is_decreasing(nums, i, j):
                if direction == "unknown":
                    direction = "Down"
                elif direction == "Up":
                    still_monotone = False
            i += 1
            j += 1

        return still_monotone


if __name__ == "__main__":
    sol = Solution()

    # Example 1: monotonically increasing
    assert sol.isMonotonic([1, 2, 2, 3]) is True, "Failed on increasing array [1, 2, 2, 3]"

    # Example 2: monotonically decreasing
    assert sol.isMonotonic([6, 5, 4, 4]) is True, "Failed on decreasing array [6, 5, 4, 4]"

    # Example 3: non-monotonic (goes up then down)
    assert sol.isMonotonic([1, 3, 2]) is False, "Failed on non-monotonic array [1, 3, 2]"

    # Edge case: leading duplicates before increasing
    assert sol.isMonotonic([1, 1, 2]) is True, "Failed on [1, 1, 2]"

    # Edge case: leading duplicates then up then down
    assert sol.isMonotonic([1, 1, 2, 1]) is False, "Failed on [1, 1, 2, 1]"

    # Edge case: all elements equal
    assert sol.isMonotonic([5, 5, 5, 5]) is True, "Failed on constant array"

    # Edge case: single element array
    assert sol.isMonotonic([7]) is True, "Failed on single element array"

    print("All tests passed successfully!")
