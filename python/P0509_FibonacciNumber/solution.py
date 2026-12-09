class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """

        result = 0

        if n <= 1:
            result = n
        else:
            # Solution 1 : recursivity
            # Runtime O(2^n)
            # Space complexity : O(n)
            # result = self.fib(n - 1) + self.fib(n - 2)

            # Solution 2 : while loop
            # Runtime : O(n)
            # Space complexity : O(1)
            nbr_minus_two = 0
            nbr_minus_one = 1

            while n > 1:
                result = nbr_minus_one + nbr_minus_two
                nbr_minus_two = nbr_minus_one
                nbr_minus_one = result
                n -= 1

        return result


if __name__ == "__main__":
    sol = Solution()

    # Edge cases (base cases & loop boundary)
    assert sol.fib(0) == 0, f"Expected 0, got {sol.fib(0)}"
    assert sol.fib(1) == 1, f"Expected 1, got {sol.fib(1)}"
    assert sol.fib(2) == 1, f"Expected 1, got {sol.fib(2)}"

    # Standard cases
    assert sol.fib(3) == 2, f"Expected 2, got {sol.fib(3)}"
    assert sol.fib(5) == 5, f"Expected 5, got {sol.fib(5)}"
    assert sol.fib(10) == 55, f"Expected 55, got {sol.fib(10)}"

    # Max constraint edge case (LeetCode 509: 0 <= n <= 30)
    assert sol.fib(30) == 832040, f"Expected 832040, got {sol.fib(30)}"

    print("All assertions passed successfully!")

