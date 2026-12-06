class Solution(object):
    def transpose(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        nbr_of_rows = len(matrix)
        nbr_of_columns = len(matrix[0])

        result = []

        for j in range(nbr_of_columns):
            row = []
            for i in range(nbr_of_rows):
                row.append(matrix[i][j])
            result.append(row)

        return result


if __name__ == "__main__":
    sol = Solution()

    # 1. Standard rectangular matrix (more columns than rows: 2x3 -> 3x2)
    assert sol.transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]], "Failed 2x3 matrix"

    # 2. Standard rectangular matrix (more rows than columns: 3x2 -> 2x3)
    assert sol.transpose([[1, 4], [2, 5], [3, 6]]) == [[1, 2, 3], [4, 5, 6]], "Failed 3x2 matrix"

    # 3. Square matrix (3x3 -> 3x3)
    assert sol.transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[1, 4, 7], [2, 5, 8],
                                                                [3, 6, 9]], "Failed 3x3 square matrix"

    # 4. Single element matrix (1x1 -> 1x1)
    assert sol.transpose([[42]]) == [[42]], "Failed 1x1 matrix"

    # 5. Single row matrix / row vector (1x4 -> 4x1)
    assert sol.transpose([[1, 2, 3, 4]]) == [[1], [2], [3], [4]], "Failed 1x4 row vector"

    # 6. Single column matrix / column vector (4x1 -> 1x4)
    assert sol.transpose([[1], [2], [3], [4]]) == [[1, 2, 3, 4]], "Failed 4x1 column vector"

    # 7. Matrix with negative numbers and zeros
    assert sol.transpose([[-1, 0], [5, -10]]) == [[-1, 5], [0, -10]], "Failed negative/zero values"

    print("All test cases passed successfully!")
