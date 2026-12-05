class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        max_loops = len(nums)
        missing_nbr = [True] * max_loops

        result = []

        for i in range(max_loops):
            current = nums[i]
            missing_nbr[current - 1] = False

        for i in range(max_loops):
            if missing_nbr[i]:
                result.append(i + 1)

        return result


if __name__ == "__main__":
    sol = Solution()

    # Standard cases
    assert sol.findDisappearedNumbers(list((4, 3, 2, 7, 8, 2, 3, 1))) == list((5, 6)), "Failed standard case with multiple missing numbers"
    assert sol.findDisappearedNumbers(list((1, 1))) == list((2,)), "Failed short list with duplicate"

    # Edge case: No missing numbers (all numbers from 1 to n are present)
    assert sol.findDisappearedNumbers(list((1, 2, 3, 4, 5))) == list(), "Failed sorted complete list"
    assert sol.findDisappearedNumbers(list((5, 3, 1, 4, 2))) == list(), "Failed unsorted complete list"

    # Edge case: Single element list
    assert sol.findDisappearedNumbers(list((1,))) == list(), "Failed single element"

    # Edge case: All elements are identical
    assert sol.findDisappearedNumbers(list((2, 2))) == list((1,)), "Failed all identical elements (missing 1)"
    assert sol.findDisappearedNumbers(list((1, 1, 1, 1))) == list((2, 3, 4)), "Failed all 1s"
    assert sol.findDisappearedNumbers(list((4, 4, 4, 4))) == list((1, 2, 3)), "Failed all max values"

    # Edge case: Missing boundaries (first or last number missing)
    assert sol.findDisappearedNumbers(list((2, 3, 4, 2))) == list((1,)), "Failed missing first element (1)"
    assert sol.findDisappearedNumbers(list((1, 2, 3, 3))) == list((4,)), "Failed missing last element (n)"

    # Edge case: Empty list
    assert sol.findDisappearedNumbers(list()) == list(), "Failed empty list"

    print("All test cases passed successfully!")



