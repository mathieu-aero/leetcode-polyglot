class Solution(object):

    def dominantIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        max_loops = len(nums)

        result = -1
        i = 0

        largest_number = max(nums)
        largest_number_index = []
        largest_number_occurrences = 0
        second_largest_number = float('-inf')

        while i < max_loops and largest_number_occurrences <= 1:
            current = nums[i]
            if current == largest_number:
                largest_number_occurrences += 1
                largest_number_index.append(i)
            elif current > second_largest_number:
                second_largest_number = current
            i += 1

        if largest_number_occurrences > 1:
            result = -1
        elif second_largest_number * 2 <= largest_number:
            result = largest_number_index[0]

        return result


if __name__ == "__main__":
    sol = Solution()
    # Standard cases
    assert sol.dominantIndex([3, 6, 1, 0]) == 1, "Failed on standard valid case"
    assert sol.dominantIndex([1, 2, 3, 4]) == -1, "Failed when largest is less than twice the second largest"

    # Single element array
    assert sol.dominantIndex([1]) == 0, "Failed on single positive element"
    assert sol.dominantIndex([0]) == 0, "Failed on single zero element"
    assert sol.dominantIndex([-5]) == 0, "Failed on single negative element"

    # Two elements & exact boundary (largest == 2 * second_largest)
    assert sol.dominantIndex([2, 4]) == 1, "Failed on exact double boundary (ascending)"
    assert sol.dominantIndex([4, 2]) == 0, "Failed on exact double boundary (descending)"
    assert sol.dominantIndex([3, 5]) == -1, "Failed just below double boundary"

    # Zeros & duplicates
    assert sol.dominantIndex([0, 0, 1, 0]) == 2, "Failed with multiple zeros and one positive"
    assert sol.dominantIndex([0, 0]) == -1, "Failed when all elements are zero (duplicate largest)"
    assert sol.dominantIndex([6, 6, 1, 0]) == -1, "Failed when largest number is duplicated"
    assert sol.dominantIndex([3, 3, 6]) == 2, "Failed when second largest number is duplicated"

    # Negative numbers
    assert sol.dominantIndex([-2, -5]) == 0, "Failed on negative numbers where -2 >= 2 * (-5)"
    assert sol.dominantIndex([-5, -2]) == 1, "Failed on negative numbers (ascending)"
    assert sol.dominantIndex([-3, -2]) == 1, "Failed on negative numbers where -2 >= 2 * (-3)"
    assert sol.dominantIndex([-2, -2]) == -1, "Failed on duplicate negative numbers"
    assert sol.dominantIndex([-1, 0]) == 1, "Failed on negative and zero (0 >= 2 * -1)"
    assert sol.dominantIndex([-5, 1]) == 1, "Failed on negative and positive"

    print("All test cases passed successfully!")
