class Solution(object):

    def square_number(self, nums, index):
        result = nums[index] * nums[index]
        return result

    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        left_index = 0
        right_index = n - 1
        write_index = n - 1
        result = [0] * n

        while left_index <= right_index:
            left = self.square_number(nums, left_index)
            right = self.square_number(nums, right_index)
            if left <= right:
                result[write_index] = right
                right_index -= 1
            else:
                result[write_index] = left
                left_index += 1
            write_index -= 1

        return result


if __name__ == "__main__":
    sol = Solution()

    # Example 1: mixed negative, zero, and positive numbers
    assert sol.sortedSquares(list((-4, -1, 0, 3, 10))) == list((0, 1, 9, 16, 100)), "Failed on Example 1"

    # Example 2: mixed negative and positive numbers with duplicates
    assert sol.sortedSquares(list((-7, -3, 2, 3, 11))) == list((4, 9, 9, 49, 121)), "Failed on Example 2"

    # Edge case: all negative numbers
    assert sol.sortedSquares(list((-5, -3, -2, -1))) == list((1, 4, 9, 25)), "Failed on all negative numbers"

    # Edge case: all positive numbers
    assert sol.sortedSquares(list((1, 2, 3, 4))) == list((1, 4, 9, 16)), "Failed on all positive numbers"

    # Edge case: single element array
    assert sol.sortedSquares(list((-3,))) == list((9,)), "Failed on single element array"

    print("All tests passed successfully!")
