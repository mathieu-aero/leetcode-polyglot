class Solution(object):
    def summaryRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: List[str]
        """

        covers_all_numbers = []

        if nums:
            count = nums[0]
            max_loops = len(nums)
            current_valid_position = 0
            last_valid_position = 0
            message = ""

            for i in range(1, max_loops):
                expected = nums[i]
                if expected == (count + 1):
                    last_valid_position = i
                    count += 1
                else:
                    if current_valid_position == last_valid_position:
                        message = str(nums[current_valid_position])
                        covers_all_numbers.append(message)
                    else:
                        message = str(nums[current_valid_position]) + "->" + str(nums[last_valid_position])
                        covers_all_numbers.append(message)
                    current_valid_position = i
                    last_valid_position = i
                    count = nums[i]

            if current_valid_position == last_valid_position:
                message = str(nums[current_valid_position])
            else:
                message = str(nums[current_valid_position]) + "->" + str(nums[last_valid_position])

            covers_all_numbers.append(message)

            return covers_all_numbers
        else:
            return []


if __name__ == "__main__":
    sol = Solution()
    # Standard test cases
    assert sol.summaryRanges([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"], "Failed on"
    assert sol.summaryRanges([0, 2, 3, 4, 6, 8, 9]) == ["0", "2->4", "6", "8->9"], "Failed on"
    assert sol.summaryRanges([]) == [], "Failed on []"
    assert sol.summaryRanges([1, 3, 4, 5, 8]) == ["1", "3->5", "8"], "Failed on"
    assert sol.summaryRanges([1, 2, 3, 6, 8, 10, 11, 12]) == ["1->3", "6", "8", "10->12"], "Failed on"

    # Edge cases
    assert sol.summaryRanges([5]) == ["5"], "Failed on single element"
    assert sol.summaryRanges([-2, -1, 0, 2]) == ["-2->0", "2"], "Failed on negative numbers"

    print("All tests passed successfully!")