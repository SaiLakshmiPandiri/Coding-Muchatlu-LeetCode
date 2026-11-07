# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: bool
        """
        # Create a string representation of the linked list values
        res = ""
        temp = head
        while temp:
            res += str(temp.val)
            temp = temp.next
        
        # Check if the string is equal to its reverse
        return res == res[::-1]

# Local terminal execution and test driver
if __name__ == "__main__":
    # Helper to build linked list from list
    def build_linked_list(arr):
        if not arr:
            return None
        head = ListNode(arr[0])
        curr = head
        for val in arr[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        return head

    solution = Solution()
    
    # Test Case 1: [1, 2, 2, 1] -> True
    head1 = build_linked_list([1, 2, 2, 1])
    print(f"Test 1 Output: {solution.isPalindrome(head1)}")  # Expected: True
    
    # Test Case 2: [1, 2] -> False
    head2 = build_linked_list([1, 2])
    print(f"Test 2 Output: {solution.isPalindrome(head2)}")  # Expected: False
