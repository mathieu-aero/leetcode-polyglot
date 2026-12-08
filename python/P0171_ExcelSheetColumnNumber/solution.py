import string

"""
    Runtime : O(n)
    Space Complexity : O(1)
"""
class Solution(object):
    def titleToNumber(self, columnTitle):
        """
        :type columnTitle: str
        :rtype: int
        """

        alphabet = string.ascii_uppercase
        column_to_index = {}
        result = 0

        for i, letter in enumerate(alphabet):
            column_to_index[letter] = i + 1

        # Solution 1 - iterating from right to left
        #k = 0
        #n = len(columnTitle)
        #for i in range(n - 1, - 1, -1):
            #result += column_to_index[columnTitle[i]] * 26 ** k
            #k += 1

        #Solution 2 - iterating from left to right
        # Avoid doing 26 power k at each loop
        for letter in columnTitle:
            result = result * 26 + column_to_index[letter]

        return result


if __name__ == "__main__":
    solution = Solution()

    # Edge cases: Single letter boundaries
    assert solution.titleToNumber("A") == 1, "Failed on minimum single letter 'A'"
    assert solution.titleToNumber("Z") == 26, "Failed on maximum single letter 'Z'"

    # Edge cases: Transition from 1 to 2 letters
    assert solution.titleToNumber("AA") == 27, "Failed on first two-letter column 'AA'"
    assert solution.titleToNumber("AZ") == 52, "Failed on 'AZ'"
    assert solution.titleToNumber("BA") == 53, "Failed on 'BA'"

    # Standard multi-letter cases
    assert solution.titleToNumber("ZY") == 701, "Failed on 'ZY'"
    assert solution.titleToNumber("ZZ") == 702, "Failed on 'ZZ'"
    assert solution.titleToNumber("AAA") == 703, "Failed on first three-letter column 'AAA'"

    # Edge case: Excel maximum column limit (16,384)
    assert solution.titleToNumber("XFD") == 16384, "Failed on Excel max column 'XFD'"

    # Edge case: LeetCode upper constraint (7 letters: "FXSHRXW" = 2^31 - 1)
    assert solution.titleToNumber("FXSHRXW") == 2147483647, "Failed on LeetCode max constraint 'FXSHRXW'"

    print("All test cases passed successfully!")