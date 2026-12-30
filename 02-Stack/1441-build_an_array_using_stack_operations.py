class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:

        res = []
        target = set(target)
        val = max(target)
        i = 1

        while i <= n:
            res.append("Push")

            if i not in target:
                res.append("Pop")
            elif i == val:
                return res

            i += 1
