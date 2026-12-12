class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """

        first_array_max_range = len(nums1)
        second_array_max_range = len(nums2)
        first_array_is_smaller = False
        potential_pairs = {}
        result = []

        if first_array_max_range < second_array_max_range:
            first_array_is_smaller = True
            for i in range(first_array_max_range):
                if nums1[i] in potential_pairs:
                    potential_pairs[nums1[i]] += 1
                else:
                    potential_pairs[nums1[i]] = 1
        else:
            for i in range(second_array_max_range):
                if nums2[i] in potential_pairs:
                    potential_pairs[nums2[i]] += 1
                else:
                    potential_pairs[nums2[i]] = 1

        if first_array_is_smaller:
            for i in range(second_array_max_range):
                if nums2[i] in potential_pairs:
                    if potential_pairs[nums2[i]] > 0:
                        result.append(nums2[i])
                        potential_pairs[nums2[i]] -= 1
                    else:
                        del potential_pairs[nums2[i]]
        else:
            for i in range(first_array_max_range):
                if nums1[i] in potential_pairs:
                    if potential_pairs[nums1[i]] > 0:
                        result.append(nums1[i])
                        potential_pairs[nums1[i]] -= 1
                    else:
                        del potential_pairs[nums1[i]]

        return result


if __name__ == "__main__":
    sol = Solution()

    # 1. Standard LeetCode examples
    assert sorted(sol.intersect(list((1, 2, 2, 1)), list((2, 2)))) == list((2, 2)), "Failed Example 1"
    assert sorted(sol.intersect(list((4, 9, 5)), list((9, 4, 9, 8, 4)))) == list((4, 9)), "Failed Example 2"

    # 2. Single element arrays (match & no match)
    assert sol.intersect(list((5,)), list((5,))) == list((5,)), "Failed single element match"
    assert sol.intersect(list((5,)), list((10,))) == list(), "Failed single element no match"

    # 3. Disjoint arrays (no intersection)
    assert sol.intersect(list((1, 2, 3)), list((4, 5, 6))) == list(), "Failed disjoint arrays"

    # 4. Identical arrays (different order)
    assert sorted(sol.intersect(list((1, 2, 3)), list((3, 2, 1)))) == list((1, 2, 3)), "Failed identical arrays"

    # 5. All elements identical with different frequencies
    assert sol.intersect(list((7, 7, 7, 7)), list((7, 7))) == list((7, 7)), "Failed duplicate frequencies"

    # 6. Boundary values from constraints (0 and 1000)
    assert sorted(sol.intersect(list((0, 1000, 0)), list((1000, 0, 500)))) == list((0, 1000)), "Failed boundary values (0 and 1000)"

    # 7. Huge size difference (nums1 << nums2 and nums1 >> nums2)
    assert sol.intersect(list((42,)), list((1,)) * 999 + list((42,))) == list((42,)), "Failed nums1 << nums2"
    assert sol.intersect(list((1,)) * 999 + list((42,)), list((42,))) == list((42,)), "Failed nums1 >> nums2"

    # 8. Maximum constraint length (1000 elements)
    assert sorted(sol.intersect(list((1,)) * 1000, list((1,)) * 1000)) == list((1,)) * 1000, "Failed max length constraint"

    # 9. Empty intersection despite matching lengths
    assert sol.intersect(list((0,)) * 1000, list((1000,)) * 1000) == list(), "Failed max length disjoint"

    print("All edge cases passed successfully!")
