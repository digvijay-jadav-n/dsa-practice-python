class Solution:

    # Approach 1: String Conversion + Two Pointers
    # Time Complexity: O(log x)
    # Space Complexity: O(log x)

    def isPalindrome_string(self, x: int) -> bool:

        x = str(x)
        i = 0
        j = len(x) - 1

        while i < j:

            if x[i] != x[j]:
                return False

            i += 1
            j -= 1

        return True


    # Approach 2: Mathematical Approach
    # Time Complexity: O(log x)
    # Space Complexity: O(1)

    def isPalindrome_math(self, x: int) -> bool:

        if x < 0:
            return False

        div = 1

        while x >= div * 10:
            div *= 10

        while div > 0:

            if x // div != x % 10:
                return False

            x = (x % div) // 10
            div //= 100

        return True
