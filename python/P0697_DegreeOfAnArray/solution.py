"""
Time complexity : O(n)
Space complexity : O(n)
"""

class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        array_degree = {}
        first = {}
        last = {}
        max_keys = []
        min_length = len(nums)

        for i, val in enumerate(nums):
            if val in array_degree:
                array_degree[val] += 1
                last[val] = i
            else:
                array_degree[val] = 1
                first[val] = i
                last[val] = i

        max_degree = max(array_degree.values())

        for key, count in array_degree.items():
            if count == max_degree:
                max_keys.append(key)

        for element in max_keys:
            current_length = last[element] - first[element] + 1
            min_length = min(min_length, current_length)

        return min_length

if __name__ == "__main__":
    sol = Solution()

    # Standard LeetCode examples
    assert sol.findShortestSubArray([1, 2, 2, 3, 1]) == 2
    assert sol.findShortestSubArray([1, 2, 2, 3, 1, 4, 2]) == 6

    # Edge case: Single element array
    assert sol.findShortestSubArray([42]) == 1

    # Edge case: All elements are unique (degree = 1)
    assert sol.findShortestSubArray([1, 2, 3, 4, 5]) == 1

    # Edge case: All elements are identical
    assert sol.findShortestSubArray([7, 7, 7, 7]) == 4

    # Edge case: Multiple elements tied for max degree with different spans
    assert sol.findShortestSubArray([1, 3, 2, 2, 3, 1]) == 2

    # Edge case: Max degree element appears only at the very start and end
    assert sol.findShortestSubArray([5, 1, 2, 3, 4, 5]) == 6

    # Edge case: Array containing zeros and large boundary numbers
    assert sol.findShortestSubArray([0, 49999, 0]) == 3

    print("All assertions passed successfully!")
