class Solution(object):

    @staticmethod
    def available_space(flowerbed):
        max_range = len(flowerbed)
        i = 0
        count = 0

        if max_range > 1:
            while i < max_range:
                if flowerbed[i] == 0:
                    if i == 0 and flowerbed[i + 1] == 0:
                        count += 1
                        flowerbed[i] = 1
                    elif i <= max_range - 2 and flowerbed[i - 1] == 0 and flowerbed[i + 1] == 0:
                        count += 1
                        flowerbed[i] = 1
                    elif i == max_range - 1 and flowerbed[i - 1] == 0:
                        count += 1
                i += 1
        elif flowerbed[0] == 0:
            count += 1

        return count

if __name__ == "__main__":
    sol = Solution()

    # 1. Single-element flowerbeds (edge cases)
    assert sol.available_space([0]) == 1, "Failed on single empty plot"
    assert sol.available_space([1]) == 0, "Failed on single occupied plot"

    # 2. Two-element flowerbeds
    assert sol.available_space([0, 0]) == 1, "Failed on two empty plots"
    assert sol.available_space([1, 0]) == 0, "Failed on"
    assert sol.available_space([0, 1]) == 0, "Failed on"
    assert sol.available_space([1, 1]) == 0, "Failed on"

    # 3. Boundary placements (planting at index 0 and last index)
    assert sol.available_space([0, 0, 1]) == 1, "Failed planting at the start"
    assert sol.available_space([1, 0, 0]) == 1, "Failed planting at the end"
    assert sol.available_space([0, 0, 1, 0, 0]) == 2, "Failed planting at both ends"

    # 4. All empty or all full flowerbeds
    assert sol.available_space([0, 0, 0]) == 2, "Failed on odd all-empty plots"
    assert sol.available_space([0, 0, 0, 0]) == 2, "Failed on even all-empty plots"
    assert sol.available_space([0, 0, 0, 0, 0]) == 3, "Failed on 5 empty plots"
    assert sol.available_space([1, 1, 1]) == 0, "Failed on all-occupied plots"

    # 5. Standard LeetCode examples & tight spacing
    assert sol.available_space([1, 0, 0, 0, 1]) == 1, "Failed on standard case 1"
    assert sol.available_space([1, 0, 1, 0, 1]) == 0, "Failed on alternating plots"
    assert sol.available_space([1, 0, 0, 0, 0, 1]) == 1, "Failed on 4 consecutive zeros between ones"

    print("All edge cases and standard tests passed successfully!")
