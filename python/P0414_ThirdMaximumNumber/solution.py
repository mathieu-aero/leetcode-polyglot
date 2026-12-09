class Solution(object):

    # Time complexity : O(n)
    # Space complexity : O(1)
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        result = first = second = third = float("-inf")

        for num in nums:
            if num > first:
                third, second, first = second, first, num
            elif num > second and num < first:
                third, second = second, num
            elif num > third and num < second:
                third = num

        if third == float("-inf"):
            result = first
        else:
            result = third

        return result


if __name__ == "__main__":
    sol = Solution()

    # Standard cases with 3 or more distinct numbers
    assert sol.thirdMax([3, 2, 1]) == 1, "Failed standard descending order"
    assert sol.thirdMax([1, 2, 3]) == 1, "Failed standard ascending order"
    assert sol.thirdMax([5, 2, 4, 1, 3]) == 3, "Failed unsorted array"

    # Fewer than 3 distinct numbers (should return the maximum)
    assert sol.thirdMax([1, 2]) == 2, "Failed 2 elements array"
    assert sol.thirdMax([1]) == 1, "Failed single element array"

    # Duplicates handling
    assert sol.thirdMax([2, 2, 3, 1]) == 1, "Failed array with duplicates and 3 distinct values"
    assert sol.thirdMax([2, 2, 2]) == 2, "Failed array with all identical elements"
    assert sol.thirdMax([1, 1, 2]) == 2, "Failed array with duplicates and only 2 distinct values"

    # Negative numbers and zeros
    assert sol.thirdMax([-1, -2, -3]) == -3, "Failed negative numbers"
    assert sol.thirdMax([-1, -2]) == -1, "Failed 2 negative numbers"
    assert sol.thirdMax([0, 0, 0]) == 0, "Failed all zeros"
    assert sol.thirdMax([-5, 0, 5, -10]) == -5, "Failed mix of negative, zero, and positive"

    # Extreme values (32-bit integer bounds and float("-inf") edge case)
    assert sol.thirdMax([1, 2, -2147483648]) == -2147483648, "Failed minimum 32-bit integer"
    assert sol.thirdMax([2147483647, -2147483648, 0]) == -2147483648, "Failed 32-bit min and max bounds"
    assert sol.thirdMax([-2147483648, -2147483648, -2147483648]) == -2147483648, "Failed duplicate 32-bit min"

    print("All edge cases passed successfully!")
