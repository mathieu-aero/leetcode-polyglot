class Solution(object):
    def diagonalSum(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: int
        """

        n = len(mat)
        result = 0

        for i in range(n):
            result += mat[i][i]
            result += mat[i][-1 - i]

        # Check if the matrix diagonals intersect
        if n % 2 == 1:
            center = n // 2
            result -= mat[center][center]

        return result

if __name__ == "__main__":
    sol = Solution()

    # Edge case 1: 1x1 matrix (single intersecting element)
    mat_1x1 = [[5]]
    assert sol.diagonalSum(mat_1x1) == 5, "Failed on 1x1 matrix"

    # Edge case 2: 2x2 matrix (smallest even matrix, no intersection)
    mat_2x2 = [
        [1, 2],
        [3, 4]
    ]
    assert sol.diagonalSum(mat_2x2) == 10, "Failed on 2x2 matrix"

    # Edge case 3: 3x3 matrix (odd matrix, diagonals intersect at center = 5)
    mat_3x3 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    assert sol.diagonalSum(mat_3x3) == 25, "Failed on 3x3 matrix"

    # Edge case 4: 4x4 matrix of ones (even matrix, 8 distinct diagonal elements)
    mat_4x4 = [
        [1, 1, 1, 1],
        [1, 1, 1, 1],
        [1, 1, 1, 1],
        [1, 1, 1, 1]
    ]
    assert sol.diagonalSum(mat_4x4) == 8, "Failed on 4x4 matrix"

    # Edge case 5: Matrix with negative numbers and zeros
    mat_neg = [
        [-1,  0, -2],
        [ 0, -3,  0],
        [-4,  0, -5]
    ]
    assert sol.diagonalSum(mat_neg) == -15, "Failed on negative numbers"

    # Edge case 6: Matrix of all zeros
    mat_zeros = [
        [0, 0],
        [0, 0]
    ]
    assert sol.diagonalSum(mat_zeros) == 0, "Failed on all-zeros matrix"

    # Edge case 7: Empty matrix
    mat_empty = []
    assert sol.diagonalSum(mat_empty) == 0, "Failed on empty matrix"

    print("All edge case tests passed successfully!")