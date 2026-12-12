# Problem: 876. Middle of the Linked List
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/middle-of-the-linked-list/
# Video Explanation (Telugu): https://youtu.be/6sHq1_JW4aA
#
# Time Complexity: O(N) - single pass using slow and fast pointers
# Space Complexity: O(1) - constant extra space used


# Definition for singly-linked list.
class ListNode(object):

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):

    def middleNode(self, head):
        """
        :type head: Optional[ListNode]

        :rtype: Optional[ListNode]
        """
        slow = head
        fast = head
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
        return slow


# Helper to print list from a given node:
def print_list(node):
    vals = []
    while node:
        vals.append(node.val)
        node = node.next
    return vals


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    print(print_list(sol.middleNode(head)))  # Output: [3, 4, 5]
