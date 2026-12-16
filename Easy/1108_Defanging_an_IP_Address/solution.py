# Problem: 1108. Defanging an IP Address
# Difficulty: Easy
# LeetCode Link: https://leetcode.com/problems/defanging-an-ip-address/
# Video Explanation (Telugu): https://youtube.com/shorts/GV80KP9BtOU
#
# Time Complexity: O(N) - scans the string of length N to replace "." with "[.]"
# Space Complexity: O(N) - returns a new string with replaced characters


class Solution(object):
    def defangIPaddr(self, address):
        """
        :type address: str
        :rtype: str
        """
        return address.replace(".", "[.]")


# Example test run:
if __name__ == "__main__":
    sol = Solution()

    # Test 1
    addr1 = "1.1.1.1"
    print(f"Test 1 -> {sol.defangIPaddr(addr1)}")  # Output: "1[.]1[.]1[.]1"

    # Test 2
    addr2 = "255.100.50.0"
    print(f"Test 2 -> {sol.defangIPaddr(addr2)}")  # Output: "255[.]100[.]50[.]0"
