class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """

        current_sum = 0

        for i in range(k):
            current_sum += nums[i]

        max_sum = current_sum

        current_loop = 1
        nbr_of_loops = len(nums) - k

        while current_loop <= nbr_of_loops:
            current_sum = current_sum - nums[current_loop - 1] + nums[current_loop + k - 1]

            if current_sum > max_sum:
                max_sum = current_sum
            current_loop += 1

        return float(max_sum) / k

if __name__ == "__main__":
    sol = Solution()

    # Standard examples
    assert abs(sol.findMaxAverage([1, 12, -5, -6, 50, 3], 4) - 12.75) < 1e-5
    assert abs(sol.findMaxAverage([5], 1) - 5.0) < 1e-5

    # Edge case: All negative numbers
    assert abs(sol.findMaxAverage([-1, -12, -5, -6, -50, -3], 2) - (-5.5)) < 1e-5

    # Edge case: Window size equals array length (k == n)
    assert abs(sol.findMaxAverage([2, 4, 6, 8], 4) - 5.0) < 1e-5

    # Edge case: Window size of 1 (k == 1) with mixed values
    assert abs(sol.findMaxAverage([-10, 0, 7, -3], 1) - 7.0) < 1e-5

    # Edge case: All zeros
    assert abs(sol.findMaxAverage([0, 0, 0, 0], 3) - 0.0) < 1e-5

    # Edge case: Maximum subarray at the very beginning
    assert abs(sol.findMaxAverage([50, 40, 1, 2, 3], 2) - 45.0) < 1e-5

    # Edge case: Maximum subarray at the very end
    assert abs(sol.findMaxAverage([1, 2, 3, 40, 50], 2) - 45.0) < 1e-5

    print("All test cases passed successfully!")
