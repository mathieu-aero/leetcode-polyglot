class Solution(object):
    def findErrorNums(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        max_range = len(nums)
        missing_number = [True] * max_range
        duplicate = 0

        for i in range(max_range):
            if missing_number[nums[i] - 1] == True:
                missing_number[nums[i] - 1] = False
            else:
                duplicate = nums[i]

        i = 0

        while i < max_range and missing_number[i] == False:
            i += 1

        return [duplicate, i + 1]


if __name__ == "__main__":
    sol = Solution()

    # Basic unsorted case
    assert sol.findErrorNums(list((1, 2, 2, 4))) == list((2, 3)), "Failed basic unsorted case"

    # Minimum array length (n = 2) - duplicate at the start, missing at the end
    assert sol.findErrorNums(list((1, 1))) == list((1, 2)), "Failed minimum length"

    # Minimum array length (n = 2) - duplicate at the end, missing at the start
    assert sol.findErrorNums(list((2, 2))) == list((2, 1)), "Failed minimum length"

    # Reverse sorted order
    assert sol.findErrorNums(list((4, 3, 2, 2))) == list((2, 1)), "Failed reverse order"

    # Missing number is 1 (first element of the range)
    assert sol.findErrorNums(list((3, 2, 3, 4, 5))) == list((3, 1)), "Failed when missing number is 1"

    # Missing number is n (last element of the range)
    assert sol.findErrorNums(list((1, 2, 3, 4, 4))) == list((4, 5)), "Failed when missing number is n"

    # Duplicate is 1, missing is n
    assert sol.findErrorNums(list((1, 2, 3, 1))) == list((1, 4)), "Failed when duplicate is 1 and missing is n"

    # Duplicate is n, missing is 1
    assert sol.findErrorNums(list((4, 2, 3, 4))) == list((4, 1)), "Failed when duplicate is n and missing is 1"

    print("All test cases passed successfully!")
