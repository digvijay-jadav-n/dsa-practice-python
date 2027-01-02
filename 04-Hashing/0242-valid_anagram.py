class Solution:

    # Approach: Frequency Counting Using One Dictionary
    # Time Complexity: O(n)
    # Space Complexity: O(k), where k is the number of distinct characters

    def isAnagram(self, s: str, t: str) -> bool:
        count_dict = {}

        if len(s) != len(t):
            return False

        for i in s:
            count_dict[i] = count_dict.get(i, 0) + 1

        for j in t:
            if j not in count_dict:
                return False

            count_dict[j] -= 1

            if count_dict[j] < 0:
                return False

        return True
