class Solution(object):
    def arrangeCoins(self, n):
        """
        :type n: int
        :rtype: int
        """

        # Solution 1
        # Runtime = O(square_root(n))
        # Space complexity : O(1)
        # current_row = 1

        # while n >= current_row:
        #   n -= current_row
        #   current_row += 1

        # return current_row - 1

        # Solution 2

        """
            Using Gauss formula to sum
            numbers from 1 to k
            Sk = k(k + 1)/2

            Our goal is finding the last row
            filled up by coins
            then, k(k + 1)/2 <= n

            We get a quadratic equation:
            k2 + k - 2n = 0
            Δ = b2 - 4ac
            Δ = 1 -4(-2n)
            Δ = 1 + 8n

            Negative solution cannot exist
            We have rows

            Positive solution:
            (-b + square_root(Δ))/2a
            (- 1 + square_root(1 + 8n))/2 x 1
            - 1/2 + square_root(1 + 8n)/2
            
            Runtime : O(1)
            Space complexity : O(1)

        """

        result = int(-0.5 + ((1 + 8 * n) ** 0.5) / 2)

        return result


if __name__ == "__main__":
    sol = Solution()

    # 1. Minimum constraint (n = 1 -> 1 complete row)
    assert sol.arrangeCoins(1) == 1, "Failed on minimum constraint n=1"

    # 2. Exact triangular numbers (complete staircases: 1, 3, 6, 10)
    assert sol.arrangeCoins(3) == 2, "Failed on exact staircase n=3"
    assert sol.arrangeCoins(6) == 3, "Failed on exact staircase n=6"
    assert sol.arrangeCoins(10) == 4, "Failed on exact staircase n=10"

    # 3. One coin short of completing the next row
    assert sol.arrangeCoins(2) == 1, "Failed one coin short n=2"
    assert sol.arrangeCoins(5) == 2, "Failed one coin short n=5"
    assert sol.arrangeCoins(9) == 3, "Failed one coin short n=9"

    # 4. One extra coin starting an incomplete row
    assert sol.arrangeCoins(4) == 2, "Failed one extra coin n=4"
    assert sol.arrangeCoins(7) == 3, "Failed one extra coin n=7"

    # 5. LeetCode maximum constraint: n = 2^31 - 1 (2,147,483,647)
    # 65535 * 65536 / 2 = 2,147,450,880 coins (65,535 complete rows + remainder)
    assert sol.arrangeCoins(2**31 - 1) == 65535, "Failed on max constraint 2^31 - 1"

    # 6. Precision boundary around the maximum constraint (exact 65,535 rows vs 1 coin short)
    assert sol.arrangeCoins(2147450880) == 65535, "Failed on exact 65535 rows boundary"
    assert sol.arrangeCoins(2147450879) == 65534, "Failed one coin short of 65535 rows"

    print("All tests and edge cases passed successfully!")
