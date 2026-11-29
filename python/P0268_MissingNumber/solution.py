class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        # Solution 1 : O(n) in time for the for loop | O(n) in memory for the dict
        # max_range = len(nums)
        # missing_number = {}

        # for i in range(max_range + 1):
        # missing_number[i] = i

        # for i in range(max_range):
        # del missing_number[nums[i]]

        # result = list(missing_number.keys())[0]

        # return result

        # Solution 2 : O(n) in time for the for loop | O(1) in memory
        max_range = len(nums)

        expected_sum = len(nums)
        current_sum = 0

        for i in range(max_range):
            expected_sum += i
            current_sum += nums[i]

        result = expected_sum - current_sum

        return result


if __name__ == "__main__":
    sol = Solution()

    # Example 1: missing 2 in 0..3
    assert sol.missingNumber(list((3, 0, 1))) == 2, "Failed on Example 1"

    # Example 2: missing 2 in 0..2
    assert sol.missingNumber(list((0, 1))) == 2, "Failed on Example 2"

    # Example 3: missing 8 in 0..9
    assert sol.missingNumber(list((9, 6, 4, 2, 3, 5, 7, 0, 1))) == 8, "Failed on Example 3"

    # Edge case: missing 0
    assert sol.missingNumber(list((1, 2, 3))) == 0, "Failed when 0 is missing"

    # Edge case: single element (0) -> missing 1
    assert sol.missingNumber(list((0,))) == 1, "Failed on single element (0)"

    # Edge case: single element (1) -> missing 0
    assert sol.missingNumber(list((1,))) == 0, "Failed on single element (1)"

    print("All tests passed successfully!")



