class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not t and not s: return True
        if not s: return True
        if not t: return False

        target = 0

        for i in range(len(t)):
            if t[i] == s[target]:
                target += 1
                if target >= len(s):
                    return True

        return True if target >= len(s) else False