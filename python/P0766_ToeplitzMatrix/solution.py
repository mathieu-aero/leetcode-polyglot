class Solution(object):
    def isToeplitzMatrix(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: bool
        """

        row_max_index = len(matrix) - 2
        column_max_index = len(matrix[0]) - 2
        row = 0
        col = 0
        valid_toeplitz_matrix = True

        # By transitivity, if A == B and B == C, then A == C.
        # We only need to iterate up to the second-to-last row and column.
        while row <= row_max_index and valid_toeplitz_matrix:
            while col <= column_max_index and valid_toeplitz_matrix:
                if matrix[row][col] == matrix[row + 1][col + 1]:
                    col += 1
                else:
                    valid_toeplitz_matrix = False
            col = 0
            row += 1

        return valid_toeplitz_matrix


if __name__ == "__main__":
    sol = Solution()

    # Standard cases
    assert sol.isToeplitzMatrix([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]]) is True
    assert sol.isToeplitzMatrix([[1, 2], [2, 2]]) is False

    # Edge cases: minimal dimensions (1x1, 1xN, Nx1)
    assert sol.isToeplitzMatrix([[42]]) is True
    assert sol.isToeplitzMatrix([[1, 2, 3, 4]]) is True
    assert sol.isToeplitzMatrix([[1], [2], [3]]) is True

    # Edge cases: corner diagonals
    assert sol.isToeplitzMatrix([[1, 2, 3], [4, 1, 2], [9, 5, 1]]) is False
    assert sol.isToeplitzMatrix([[1, 2, 3], [4, 1, 9], [5, 4, 1]]) is False

    # Edge cases: negatives, zeros, identical values
    assert sol.isToeplitzMatrix([[0, -1, -2], [5, 0, -1], [8, 5, 0]]) is True
    assert sol.isToeplitzMatrix([[7, 7, 7, 7], [7, 7, 7, 7]]) is True

    print("All test cases passed successfully!")


