class Solution(object):
    def matrixReshape(self, mat, r, c):
        """
        :type mat: List[List[int]]
        :type r: int
        :type c: int
        :rtype: List[List[int]]
        """

        nbr_of_rows = len(mat)
        nbr_of_columns = len(mat[0])
        result = []
        flat = []
        k = 0

        if nbr_of_rows * nbr_of_columns == r * c:
            for i in range(nbr_of_rows):
                for j in range(nbr_of_columns):
                    flat.append(mat[i][j])
            for i in range(r):
                row = []
                for j in range(c):
                    row.append(flat[k])
                    k += 1
                result.append(row)

        else:
            result = mat
        return result

if __name__ == "__main__":
    sol = Solution()

    # 1. Standard case: 2x2 reshaped to 1x4
    assert sol.matrixReshape([[1, 2], [3, 4]], 1, 4) == [[1, 2, 3, 4]], "Failed standard 2x2 to 1x4"

    # 2. Standard case: 2x2 reshaped to 4x1 (single column)
    assert sol.matrixReshape([[1, 2], [3, 4]], 4, 1) == [[1], [2], [3], [4]], "Failed 2x2 to 4x1"

    # 3. Impossible reshape: different total elements (returns original matrix)
    assert sol.matrixReshape([[1, 2], [3, 4]], 2, 4) == [[1, 2], [3, 4]], "Failed invalid dimensions"

    # 4. Same dimensions as input (no actual change)
    assert sol.matrixReshape([[1, 2], [3, 4]], 2, 2) == [[1, 2], [3, 4]], "Failed identical dimensions"

    # 5. Edge case: 1x1 matrix (minimum constraint size)
    assert sol.matrixReshape([[5]], 1, 1) == [[5]], "Failed 1x1 valid reshape"
    assert sol.matrixReshape([[5]], 1, 2) == [[5]], "Failed 1x1 invalid reshape"

    # 6. Edge case: negative numbers and zeros
    assert sol.matrixReshape([[-1, 0, -5], [10, -1000, 1000]], 3, 2) == [
        [-1, 0],
        [-5, 10],
        [-1000, 1000],
    ], "Failed negative and boundary values"

    print("All test cases passed successfully!")
