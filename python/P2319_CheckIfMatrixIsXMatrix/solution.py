class Solution(object):
    def checkXMatrix(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: bool
        """

        rows = len(grid)
        columns = len(grid[0])
        x_matrix = True
        i = 0
        j = 0

        while i < rows and x_matrix:
            while j < columns and x_matrix:
                if i == j or j == columns - 1 - i:
                    if grid[i][j] == 0:
                        x_matrix = False
                else:
                    if grid[i][j] > 0:
                        x_matrix = False
                j += 1
            i += 1
            j = 0

        return x_matrix


if __name__ == "__main__":
    sol = Solution()

    # 1. Nominal cases (Even 4x4 grid and Odd 3x3 grid with central intersection)
    grid_4x4_valid = list((
        list((2, 0, 0, 1)),
        list((0, 3, 1, 0)),
        list((0, 5, 2, 0)),
        list((4, 0, 0, 2))
    ))
    assert sol.checkXMatrix(grid_4x4_valid) is True, "Error: Valid 4x4 grid rejected"

    grid_3x3_valid = list((
        list((2, 0, 1)),
        list((0, 5, 0)),
        list((3, 0, 4))
    ))
    assert sol.checkXMatrix(grid_3x3_valid) is True, "Error: Valid 3x3 grid rejected"

    # 2. Edge case: Minimum 1x1 grid (single cell belongs to both diagonals)
    grid_1x1_valid = list((list((1,)),))
    assert sol.checkXMatrix(grid_1x1_valid) is True, "Error: Valid 1x1 grid rejected"

    grid_1x1_zero = list((list((0,)),))
    assert sol.checkXMatrix(grid_1x1_zero) is False, "Error: Zero 1x1 grid accepted"

    # 3. Edge case: Minimum 2x2 grid (no non-diagonal cells)
    grid_2x2_valid = list((
        list((1, 2)),
        list((3, 4))
    ))
    assert sol.checkXMatrix(grid_2x2_valid) is True, "Error: Valid 2x2 grid rejected"

    grid_2x2_zero = list((
        list((0, 2)),
        list((3, 4))
    ))
    assert sol.checkXMatrix(grid_2x2_zero) is False, "Error: 2x2 grid with zero on diagonal accepted"

    # 4. Edge case: Center of an odd grid is 0 (diagonal intersection point)
    grid_3x3_zero_center = list((
        list((2, 0, 1)),
        list((0, 0, 0)),
        list((3, 0, 4))
    ))
    assert sol.checkXMatrix(grid_3x3_zero_center) is False, "Error: Odd grid with zero center accepted"

    # 5. Edge case: Non-zero value outside the diagonals
    grid_3x3_off_diag = list((
        list((2, 9, 1)),
        list((0, 5, 0)),
        list((3, 0, 4))
    ))
    assert sol.checkXMatrix(grid_3x3_off_diag) is False, "Error: Non-zero value off-diagonal accepted"

    # 6. Edge case: Single zero hidden on the secondary diagonal
    grid_3x3_sec_diag_zero = list((
        list((2, 0, 0)),
        list((0, 5, 0)),
        list((3, 0, 4))
    ))
    assert sol.checkXMatrix(grid_3x3_sec_diag_zero) is False, "Error: Zero on secondary diagonal accepted"

    # 7. Edge case: Grid filled entirely with 0s or 1s
    grid_all_zeros = list((
        list((0, 0, 0)),
        list((0, 0, 0)),
        list((0, 0, 0))
    ))
    assert sol.checkXMatrix(grid_all_zeros) is False, "Error: All-zeros grid accepted"

    grid_all_ones = list((
        list((1, 1, 1)),
        list((1, 1, 1)),
        list((1, 1, 1))
    ))
    assert sol.checkXMatrix(grid_all_ones) is False, "Error: All-ones grid accepted"

    print("All tests passed successfully.")
