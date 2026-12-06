class Solution(object):
    def modifiedMatrix(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """

        nbr_of_rows = len(matrix)
        nbr_of_columns = len(matrix[0])

        for i in range(nbr_of_columns):
            max_nbr = float("-inf")
            rows_with_minus_one = []

            for j in range(nbr_of_rows):
                if matrix[j][i] == -1:
                    rows_with_minus_one.append(j)
                elif matrix[j][i] > max_nbr:
                    max_nbr = matrix[j][i]

            for row in rows_with_minus_one:
                matrix[row][i] = max_nbr

        return matrix


if __name__ == "__main__":
    sol = Solution()

    # 1. Standard case (LeetCode Example 1)
    matrix_1 = [[1, 2, -1], [4, -1, 6], [7, 8, 9]]
    expected_1 = [[1, 2, 9], [4, 8, 6], [7, 8, 9]]
    assert sol.modifiedMatrix(matrix_1) == expected_1, f"Failed on standard case: {matrix_1}"

    # 2. No -1 in the matrix (LeetCode Example 2)
    matrix_2 = [[3, -1], [5, 2]]
    expected_2 = [[3, 2], [5, 2]]
    assert sol.modifiedMatrix(matrix_2) == expected_2, f"Failed on 2x2 case: {matrix_2}"

    # 3. Matrix with no -1 at all (should remain unchanged)
    matrix_no_neg = [[1, 2], [3, 4]]
    expected_no_neg = [[1, 2], [3, 4]]
    assert sol.modifiedMatrix(matrix_no_neg) == expected_no_neg, "Failed when matrix has no -1"

    # 4. Multiple -1s in the same column
    matrix_multi_neg = [[-1, 5], [-1, 2], [10, -1]]
    expected_multi_neg = [[10, 5], [10, 2], [10, 5]]
    assert sol.modifiedMatrix(matrix_multi_neg) == expected_multi_neg, "Failed on multiple -1s in same column"

    # 5. Rectangular matrix (more columns than rows - tests index bounds)
    matrix_wide = [[1, -1, 3, -1], [4, 5, -1, 2]]
    expected_wide = [[1, 5, 3, 2], [4, 5, 3, 2]]
    assert sol.modifiedMatrix(matrix_wide) == expected_wide, "Failed on wide rectangular matrix"

    # 6. Rectangular matrix (more rows than columns - tests index bounds)
    matrix_tall = [[1, -1], [-1, 2], [3, 4], [5, -1]]
    expected_tall = [[1, 4], [5, 2], [3, 4], [5, 4]]
    assert sol.modifiedMatrix(matrix_tall) == expected_tall, "Failed on tall rectangular matrix"

    # 7. Single row matrix (1xN) - constraint guarantees at least one non-negative per column
    matrix_single_row = [[0, 5, 10]]
    expected_single_row = [[0, 5, 10]]
    assert sol.modifiedMatrix(matrix_single_row) == expected_single_row, "Failed on single row matrix"

    # 8. Single column matrix (Nx1)
    matrix_single_col = [[-1], [0], [-1], [7]]
    expected_single_col = [[7], [0], [7], [7]]
    assert sol.modifiedMatrix(matrix_single_col) == expected_single_col, "Failed on single column matrix"

    # 9. Zeros as the maximum value in a column
    matrix_zeros = [[-1, 0], [0, -1]]
    expected_zeros = [[0, 0], [0, 0]]
    assert sol.modifiedMatrix(matrix_zeros) == expected_zeros, "Failed when column max is 0"

    # 10. Minimum size matrix (1x1)
    matrix_1x1 = [[42]]
    expected_1x1 = [[42]]
    assert sol.modifiedMatrix(matrix_1x1) == expected_1x1, "Failed on 1x1 matrix"

    print("All test cases and edge cases passed successfully!")