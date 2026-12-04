import random

class Solution(object):

    def findContentChildren(self, g, s):
        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """

        children_index = 0
        max_children = len(g)

        cookies_index = 0
        max_cookies = len(s)

        zero_sharing_spirit = 0

        if max_children > 1:
            self.sortList(g, 0, max_children - 1)

        if max_cookies > 1:
            self.sortList(s, 0, max_cookies - 1)

        while children_index < max_children and cookies_index < max_cookies:
            if g[children_index] <= s[cookies_index]:
                zero_sharing_spirit += 1
                children_index += 1
                cookies_index += 1
            elif g[children_index] > s[cookies_index]:
                cookies_index += 1

        return zero_sharing_spirit

    @staticmethod
    def swap(tab, left, right):
        temp = tab[left]
        tab[left] = tab[right]
        tab[right] = temp

    @staticmethod
    def sortList(tab, start, end):
        small = start
        current = start
        big = end

        pivot_index = random.randint(start, end)
        pivot = tab[pivot_index]

        while current <= big:
            if tab[current] < pivot:
                Solution.swap(tab, current, small)
                small += 1
                current += 1
            elif tab[current] == pivot:
                current += 1
            elif tab[current] > pivot:
                Solution.swap(tab, current, big)
                big -= 1

        if start < small - 1:
            Solution.sortList(tab, start, small - 1)
        if end > big + 1:
            Solution.sortList(tab, big + 1, end)


if __name__ == "__main__":
    sol = Solution()

    # 1. Standard cases
    assert sol.findContentChildren([1, 2, 3], [1, 1]) == 1, "Failed: only one child can be satisfied"
    assert sol.findContentChildren([1, 2], [1, 2, 3]) == 2, "Failed: all children can be satisfied"

    # 2. Empty arrays (edge cases)
    assert sol.findContentChildren([], [1, 2, 3]) == 0, "Failed: no children to feed"
    assert sol.findContentChildren([1, 2, 3], []) == 0, "Failed: no cookies available"
    assert sol.findContentChildren([], []) == 0, "Failed: both lists are empty"

    # 3. Single-element arrays (testing max_children == 1 / max_cookies == 1)
    assert sol.findContentChildren([5], [5]) == 1, "Failed: exact match with single elements"
    assert sol.findContentChildren([5], [4]) == 0, "Failed: cookie too small for single child"
    assert sol.findContentChildren([4], [5]) == 1, "Failed: cookie larger than single child's greed"

    # 4. No possible match / All matches
    assert sol.findContentChildren([10, 20, 30], [1, 2, 3]) == 0, "Failed: all cookies are too small"
    assert sol.findContentChildren([1, 2, 3], [10, 20, 30]) == 3, "Failed: all cookies are large enough"

    # 5. Duplicates (specifically stress-testing your 3-way Quicksort)
    assert sol.findContentChildren([2, 2, 2, 2], [2, 2, 2]) == 3, "Failed: identical greed and cookie sizes"
    assert sol.findContentChildren([3, 3, 3], [1, 1, 3, 3, 3]) == 3, "Failed: duplicates with extra small cookies"

    # 6. Unsorted, already sorted, and reverse-sorted arrays
    assert sol.findContentChildren([10, 9, 8, 7], [5, 6, 7, 8]) == 2, "Failed: reverse-sorted arrays"
    assert sol.findContentChildren([1, 2, 3, 4], [1, 2, 3, 4]) == 4, "Failed: already sorted arrays"

    # 7. Large values (boundary constraints from LeetCode: up to 2^31 - 1)
    max_val = 2**31 - 1
    assert sol.findContentChildren([max_val, max_val], [max_val - 1, max_val]) == 1, "Failed: max integer boundary"

    print("All edge-case assertions passed successfully!")
