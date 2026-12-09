from build_link_list import ListNode

"""
• Time Complexity: O(n)
• Space Complexity: O(1)
"""

class Solution(object):
    def middleNode(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        slow = head
        fast = head

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        return slow

if __name__ == "__main__":
    solution = Solution()

    # Edge case 1: Empty list (None)
    head_empty = ListNode.from_list([])
    assert solution.middleNode(head_empty) is None, "Failed on empty list"

    # Edge case 2: Single node list
    head_single = ListNode.from_list([1])
    res_single = solution.middleNode(head_single)
    assert res_single is not None and res_single.val == 1, "Failed on single node list"

    # Edge case 3: Two nodes list (even length, must return the second node)
    head_two = ListNode.from_list([1, 2])
    res_two = solution.middleNode(head_two)
    assert res_two is not None and res_two.val == 2, "Failed on two nodes list"

    # Standard case 4: Odd length list (LeetCode Example 1)
    head_odd = ListNode.from_list([1, 2, 3, 4, 5])
    res_odd = solution.middleNode(head_odd)
    assert res_odd is not None and res_odd.val == 3, "Failed on odd length list"

    # Standard case 5: Even length list (LeetCode Example 2)
    head_even = ListNode.from_list([1, 2, 3, 4, 5, 6])
    res_even = solution.middleNode(head_even)
    assert res_even is not None and res_even.val == 4, "Failed on even length list"

    print("All test cases passed successfully!")
