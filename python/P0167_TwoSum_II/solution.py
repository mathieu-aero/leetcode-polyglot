# Time complexity : O(n)
# Space complexity : O(1)
class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """

        left = 0
        right = len(numbers) - 1
        searching = True

        while left < right and searching:
            if numbers[left] + numbers[right] == target:
                searching = False
            elif target > numbers[left] + numbers[right]:
                left += 1
            else:
                right -= 1

        return [left + 1, right + 1]


if __name__ == "__main__":
    sol = Solution()

    # Standard case
    assert sol.twoSum([2, 7, 11, 15], 9) == list((1, 2)), "Failed standard case"

    # Minimum array length (2 elements)
    assert sol.twoSum([3, 3], 6) == list((1, 2)), "Failed minimum length with duplicates"

    # Negative numbers and zero
    assert sol.twoSum([-1, 0], -1) == list((1, 2)), "Failed negative and zero"
    assert sol.twoSum([-10, -5, 0, 3, 8], -2) == list((1, 5)), "Failed mixed negative and positive"

    # Duplicates in the array (must not use the same index twice)
    assert sol.twoSum([1, 2, 3, 4, 4, 9, 56, 90], 8) == list((4, 5)), "Failed duplicate target elements"

    # Answer at the very beginning or very end
    assert sol.twoSum([1, 2, 3, 4, 5], 3) == list((1, 2)), "Failed first two elements"
    assert sol.twoSum([1, 2, 3, 4, 5], 9) == list((4, 5)), "Failed last two elements"

    # Large values (LeetCode constraints: -1000 <= numbers[i] <= 1000)
    assert sol.twoSum([-1000, -500, 500, 1000], 0) == list((1, 4)), "Failed boundary values"

    print("All edge cases passed!")


