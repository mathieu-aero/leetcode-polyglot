class Solution(object):
    def findLHS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        all_numbers = {}
        max_value = 0

        for num in nums:
            if num in all_numbers:
                all_numbers[num] += 1
            else:
                all_numbers[num] = 1

        for key in all_numbers:
            if key + 1 in all_numbers:
                count = all_numbers[key] + all_numbers[key + 1]
                if count > max_value:
                    max_value = count

        return max_value


if __name__ == "__main__":
    sol = Solution()

    # 1. Standard cases
    assert sol.findLHS([1, 3, 2, 2, 5, 2, 3, 7]) == 5  # Classic LeetCode example ([3, 2, 2, 2, 3])
    assert sol.findLHS([1, 2, 3, 4]) == 2              # Multiple valid pairs of the same length
    assert sol.findLHS([1, 5, 2, 1, 2]) == 4           # Non-contiguous elements separated by an outlier

    # 2. Edge cases: No harmonious subsequence (should return 0)
    assert sol.findLHS([1, 1, 1, 1]) == 0              # All elements are identical (difference is 0, not 1)
    assert sol.findLHS([1, 3, 5, 7, 9]) == 0           # Gap between elements is always greater than 1
    assert sol.findLHS([5]) == 0                       # Single element array

    # 3. Negative numbers and zero
    assert sol.findLHS([-3, -2, -3, -1, -2]) == 4      # Negative numbers ([-3, -2, -3, -2])
    assert sol.findLHS([-1, 0, -1, 0, 1]) == 4         # Crossing zero ([-1, 0, -1, 0])
    assert sol.findLHS([-5, -5, -5]) == 0              # Identical negative numbers

    # 4. Ordering cases
    assert sol.findLHS([2, 2, 1, 1]) == 4              # Descending order (larger number appears first)
    assert sol.findLHS([10, 1, 11, 2, 11, 3]) == 3     # Unsorted array ([10, 11, 11])

    # 5. Large values (LeetCode constraints: up to 10^9 and -10^9)
    assert sol.findLHS([10**9, 10**9 - 1, 10**9]) == 3
    assert sol.findLHS([-10**9, -10**9 + 1]) == 2

    print("All test cases passed successfully!")

