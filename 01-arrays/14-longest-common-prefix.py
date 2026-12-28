class Solution:
    def longestCommonPrefix_horizontal_scanning(self, strs: list[str]) -> str:
        prefix = ""
        for i in range(len(strs[0])):
            for j in range(1, len(strs)):

                if i >= len(strs[j]) or strs[0][i] != strs[j][i]:
                    return prefix

            prefix += strs[0][i]

        return prefix

    def longestCommonPrefix_lexicographical(self, strs: list[str]) -> str:
        prefix = ""
        if strs == []:
            return prefix
        
        str1 = min(strs)
        str2 =max(strs)

        for i,j in zip(str1,str2):
            if i == j:
                prefix += i
            else: 
                return prefix

        return prefix
