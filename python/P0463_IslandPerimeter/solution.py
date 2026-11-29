class Solution(object):

    def check_left_side(self, grid, i, j, perimeter):
        j = j - 1
        if j < 0:
            perimeter += 1
        elif grid[i][j] == 0:
            perimeter += 1
        return perimeter

    def check_right_side(self, grid, i, j, last_column, perimeter):
        j = j + 1
        if j > last_column:
            perimeter += 1
        elif grid[i][j] == 0:
            perimeter += 1
        return perimeter

    def check_upper_side(self, grid, i, j, perimeter):
        i = i - 1
        if i < 0:
            perimeter += 1
        elif grid[i][j] == 0:
            perimeter += 1
        return perimeter

    def check_lower_side(self, grid, i, j, last_row, perimeter):
        i = i + 1
        if i > last_row:
            perimeter += 1
        elif grid[i][j] == 0:
            perimeter += 1
        return perimeter

    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        max_row = len(grid)
        last_row = max_row - 1
        max_column = len(grid[0])
        last_column = max_column - 1
        perimeter = 0

        for i in range(max_row):
            for j in range(max_column):
                if grid[i][j] == 1:
                    perimeter = self.check_left_side(grid, i, j, perimeter)
                    perimeter = self.check_right_side(grid, i, j, last_column, perimeter)
                    perimeter = self.check_upper_side(grid, i, j, perimeter)
                    perimeter = self.check_lower_side(grid, i, j, last_row, perimeter)

        return perimeter


if __name__ == "__main__":
    sol = Solution()

    # Example 1: complex island shape
    grid1 = [
        [0, 1, 0, 0],
        [1, 1, 1, 0],
        [0, 1, 0, 0],
        [1, 1, 0, 0]
    ]
    assert sol.islandPerimeter(grid1) == 16, "Failed on Example 1"

    # Example 2: single 1x1 island
    assert sol.islandPerimeter([[1]]) == 4, "Failed on single 1x1 island"

    # Example 3: 1x2 horizontal island
    assert sol.islandPerimeter([[1, 0]]) == 4, "Failed on 1x2 grid"

    # Vertical 2x1 island
    assert sol.islandPerimeter([[1], [0]]) == 4, "Failed on 2x1 grid"

    # Full 2x2 square island
    assert sol.islandPerimeter([[1, 1], [1, 1]]) == 8, "Failed on 2x2 full square"

    print("All tests passed successfully!")
