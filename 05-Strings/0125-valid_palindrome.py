class Solution:

    # Approach: Two Pointers
    # Time Complexity: O(n)
    # Space Complexity: O(n) due to lowercase string creation

    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        i = 0
        j = len(s) - 1

        while i < j:
            if s[i].isalnum() and s[j].isalnum():
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            elif s[i].isalnum() == False:
                i += 1
            elif s[j].isalnum() == False:
                j -= 1

        return True
