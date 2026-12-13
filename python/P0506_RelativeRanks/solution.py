class Solution(object):

    def quick_sort(self, sorted_score, start, end):
        if start < end:
            left, right = start, end
            pivot = sorted_score[(left + right) // 2]

            while left <= right:
                while sorted_score[left] > pivot:
                    left += 1
                while sorted_score[right] < pivot:
                    right -= 1
                if left <= right:
                    temp = sorted_score[left]
                    sorted_score[left] = sorted_score[right]
                    sorted_score[right] = temp
                    left += 1
                    right -= 1

            self.quick_sort(sorted_score, left, end)
            self.quick_sort(sorted_score, start, right)

    def findRelativeRanks(self, score):
        """
        :type score: List[int]
        :rtype: List[str]
        """

        sorted_score = list(score)

        max_range = len(score)
        start = 0
        end = max_range - 1

        result = []
        ranks = {}

        self.quick_sort(sorted_score, start, end)

        for i, val in enumerate(sorted_score):
            if i == 0:
                ranks[val] = "Gold Medal"
            elif i == 1:
                ranks[val] = "Silver Medal"
            elif i == 2:
                ranks[val] = "Bronze Medal"
            else:
                ranks[val] = str(i + 1)

        for val in score:
            result.append(ranks[val])

        return result

if __name__ == "__main__":
    sol = Solution()

    # 1. Standard case (already sorted in descending order)
    assert sol.findRelativeRanks([5, 4, 3, 2, 1]) == ["Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"]

    # 2. Unsorted scores (LeetCode Example 2)
    assert sol.findRelativeRanks([10, 3, 8, 9, 4]) == ["Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"]

    # 3. Single athlete (minimal array length n = 1)
    assert sol.findRelativeRanks([42]) == ["Gold Medal"]

    # 4. Two athletes (only Gold and Silver medals)
    assert sol.findRelativeRanks([10, 20]) == ["Silver Medal", "Gold Medal"]

    # 5. Three athletes (exact podium, no numbered ranks)
    assert sol.findRelativeRanks([30, 10, 20]) == ["Gold Medal", "Bronze Medal", "Silver Medal"]

    # 6. Sorted in ascending order (worst-case order reversal)
    assert sol.findRelativeRanks([1, 2, 3, 4, 5]) == ["5", "4", "Bronze Medal", "Silver Medal", "Gold Medal"]

    # 7. Edge case with zero score and large values (up to 10^6)
    assert sol.findRelativeRanks([0, 1000000, 500, 1]) == ["4", "Gold Medal", "Silver Medal", "Bronze Medal"]

    print("All tests passed successfully!")

