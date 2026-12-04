class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """

        # Intial solution found on my own

        i = 0

        max_range = len(nums)
        integers_found = {}

        searching_duplicate = True
        matching = False

        while i < max_range and searching_duplicate:
            if nums[i] in integers_found:
                if (i - integers_found[nums[i]]) <= k:
                    matching = True
                    searching_duplicate = False
                else:
                    integers_found[nums[i]] = i
            else:
                integers_found[nums[i]] = i
            i += 1

        return matching

        # Other solution learnt
        # Sliding window
        # Removing the oldest element if not in the set
        # It runs slower than the first proposal
        # It could be run faster with a for loop
        # And a return within the for loop
        # I do not like such habits
        # I prefer using single-entry and single-exit

        # window = set()

        # max_range = len(nums)
        # i = 0
        # searching_duplicate = True
        # matching = False

        # while i < max_range and searching_duplicate:
        # if nums[i] in window:
        # searching_duplicate = False
        # matching = True
        # else:
        # window.add(nums[i])
        # if len(window) > k:
        # window.remove(nums[i - k])

        # i += 1

        # return matching


if __name__ == "__main__":
    sol = Solution()

    # Standard cases
    assert sol.containsNearbyDuplicate([1, 2, 3, 1], 3) is True
    assert sol.containsNearbyDuplicate([1, 0, 1, 1], 1) is True
    assert sol.containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2) is False

    # Edge cases: Empty and single-element lists
    assert sol.containsNearbyDuplicate([], 1) is False
    assert sol.containsNearbyDuplicate([1], 1) is False

    # Edge case: k = 0 (indices must be distinct, so distance <= 0 is impossible)
    assert sol.containsNearbyDuplicate([1, 1], 0) is False

    # Edge case: k larger than or equal to list length
    assert sol.containsNearbyDuplicate([1, 2, 3, 1], 10) is True
    assert sol.containsNearbyDuplicate([1, 2, 3, 4], 10) is False

    # Edge case: Negative numbers and zeros
    assert sol.containsNearbyDuplicate([-1, -2, -3, -1], 3) is True
    assert sol.containsNearbyDuplicate([0, -5, 0], 1) is False

    # Edge case: Duplicate at the very end (catches off-by-one loop limits)
    assert sol.containsNearbyDuplicate([1, 2, 3, 4, 4], 1) is True

    # Edge case: First duplicate pair is too far (> k), but a later pair is valid (<= k)
    assert sol.containsNearbyDuplicate([1, 0, 0, 1, 1], 1) is True

    print("All test cases passed successfully!")






