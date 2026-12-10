class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """

        left = 0
        right = length = len(height) - 1

        water = min(height[left], height[right]) * length

        while left < right:
            if height[left] <= height[right]:
                left += 1
                shifted = left
            else:
                right -= 1
                shifted = right

            updated_length = right - left

            if height[shifted] * updated_length > water:
                water = max(water, min(height[left], height[right]) * updated_length)

        return water

if __name__ == "__main__":
    sol = Solution()

    # Standard LeetCode examples
    assert sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49, "Failed standard example"
    assert sol.maxArea([1, 1]) == 1, "Failed minimum length array"

    # Edge case: tall spike hidden after initial maximum (catches premature overwrite)
    assert sol.maxArea([1, 8, 6, 2, 5, 4, 8, 25, 7]) == 49, "Failed tall spike edge case"

    # Edge cases: zeros and flat surfaces
    assert sol.maxArea([0, 0]) == 0, "Failed all zeros (length 2)"
    assert sol.maxArea([0, 5, 0, 0, 0]) == 0, "Failed single non-zero barrier"
    assert sol.maxArea([4, 4, 4, 4]) == 12, "Failed equal heights"

    # Edge cases: strictly monotonic arrays
    assert sol.maxArea([1, 2, 3, 4, 5]) == 6, "Failed strictly increasing"
    assert sol.maxArea([5, 4, 3, 2, 1]) == 6, "Failed strictly decreasing"

    # Edge case: central tall peaks vs wide outer low walls
    assert sol.maxArea([1, 2, 100, 100, 2, 1]) == 100, "Failed central twin peaks"
    assert sol.maxArea([10, 2, 100, 100, 2, 10]) == 100, "Failed central peaks beating wide walls"

    print("All test cases passed successfully!")
