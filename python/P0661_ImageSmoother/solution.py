class Solution(object):

    def imageSmoother(self, img):
        """
        :type img: List[List[int]]
        :rtype: List[List[int]]
        """

        smoother_result = []

        rows = len(img)
        columns = len(img[0])

        for i in range(rows):
            new_row = []
            for j in range(columns):
                coordinates = [(i, j), (i - 1, j), (i - 1, j - 1), (i, j - 1), (i + 1, j - 1), (i + 1, j),
                               (i + 1, j + 1), (i, j + 1), (i - 1, j + 1)]
                count = 0
                occurences = 0
                for ele in coordinates:
                    x, y = ele
                    if 0 <= x < rows and 0 <= y < columns:
                        count += img[x][y]
                        occurences += 1
                result = count // occurences
                new_row.append(result)
            smoother_result.append(new_row)

        return smoother_result


if __name__ == "__main__":
    sol = Solution()

    # Edge case 1: 1x1 matrix (single pixel, no neighbors)
    img_1x1 = list((list((5,)),))
    expected_1x1 = list((list((5,)),))
    assert sol.imageSmoother(img_1x1) == expected_1x1, "Failed on 1x1 matrix"

    # Edge case 2: 1xN single row matrix
    img_row = list((list((10, 20, 30)),))
    expected_row = list((list((15, 20, 25)),))
    assert sol.imageSmoother(img_row) == expected_row, "Failed on single row matrix"

    # Edge case 3: Mx1 single column matrix
    img_col = list((list((10,)), list((20,)), list((30,))))
    expected_col = list((list((15,)), list((20,)), list((25,))))
    assert sol.imageSmoother(img_col) == expected_col, "Failed on single column matrix"

    # Edge case 4: All zeros
    img_zeros = list((list((0, 0)), list((0, 0))))
    expected_zeros = list((list((0, 0)), list((0, 0))))
    assert sol.imageSmoother(img_zeros) == expected_zeros, "Failed on all zeros"

    # Edge case 5: Max pixel values (255)
    img_max = list((list((255, 255)), list((255, 255))))
    expected_max = list((list((255, 255)), list((255, 255))))
    assert sol.imageSmoother(img_max) == expected_max, "Failed on max values"

    # Standard LeetCode example 1 (3x3 uniform)
    img_std1 = list((list((1, 1, 1)), list((1, 0, 1)), list((1, 1, 1))))
    expected_std1 = list((list((0, 0, 0)), list((0, 0, 0)), list((0, 0, 0))))
    assert sol.imageSmoother(img_std1) == expected_std1, "Failed on standard 3x3 example"

    # Standard LeetCode example 2 (3x3 varying)
    img_std2 = list((list((100, 200, 100)), list((200, 50, 200)), list((100, 200, 100))))
    expected_std2 = list((list((137, 141, 137)), list((141, 138, 141)), list((137, 141, 137))))
    assert sol.imageSmoother(img_std2) == expected_std2, "Failed on varying 3x3 example"

    print("All test cases passed successfully!")


