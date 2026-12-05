class Solution(object):
    def distributeCandies(self, candyType):
        """
        :type candyType: List[int]
        :rtype: int
        """

        unique_candies = set()
        total_candies = len(candyType)
        result = -1

        for i in range(total_candies):
            candy = candyType[i]
            if candy in unique_candies:
                pass
            else:
                unique_candies.add(candy)

        max_type_of_candies = len(unique_candies)
        diet = total_candies // 2

        result = min(max_type_of_candies, diet)

        return result


if __name__ == "__main__":
    solution = Solution()

    # Standard cases
    assert solution.distributeCandies([1, 1, 2, 2, 3, 3]) == 3  # 3 types, diet = 3 -> exact match
    assert solution.distributeCandies([1, 1, 2, 3]) == 2        # 3 types, diet = 2 -> limited by diet
    assert solution.distributeCandies([6, 6, 6, 6]) == 1        # 1 type, diet = 2 -> limited by unique types

    # Edge cases: minimum array length (n = 2, since n is always even per constraints)
    assert solution.distributeCandies([1, 2]) == 1              # 2 different types, diet = 1
    assert solution.distributeCandies([5, 5]) == 1              # 2 identical types, diet = 1

    # Edge cases: all unique elements
    assert solution.distributeCandies([1, 2, 3, 4, 5, 6]) == 3  # 6 unique types, diet = 3

    # Edge cases: negative values and zeros (candyType[i] in [-10^5, 10^5])
    assert solution.distributeCandies([-1, -1, 0, 0]) == 2      # Negative and zero IDs
    assert solution.distributeCandies([-100000, 100000]) == 1   # Boundary values from constraints

    # Edge cases: unsorted and non-contiguous duplicates
    assert solution.distributeCandies([4, 1, 4, 2, 4, 3]) == 3  # Interleaved duplicates

    print("All test cases passed successfully!")
