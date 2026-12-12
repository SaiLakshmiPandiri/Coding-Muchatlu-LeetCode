# Problem: 1290. Convert Binary Number in a Linked List to Integer
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/
# Video Explanation (Telugu): YOUR_YOUTUBE_VIDEO_URL_HERE
#
# Time Complexity: O(N) - single pass through the list to build the binary string
# Space Complexity: O(N) - string stores up to N bits (at most 30 nodes)


# Definition for singly-linked list.
class ListNode(object):

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution(object):

    def getDecimalValue(self, head):
        """
        :type head: Optional[ListNode]

        :rtype: int
        """
        temp = head
        res = ""
        while temp:
            res += str(temp.val)
            temp = temp.next

        return int(res, 2)


# Example test run:
if __name__ == "__main__":
    sol = Solution()
    head = ListNode(1, ListNode(0, ListNode(1)))
    print(sol.getDecimalValue(head))  # Output: 5
