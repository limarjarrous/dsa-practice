class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        for word in words:
            if not s:
                return True
            if not s.startswith(word):
                return False
            s = s[len(word):]

        return True if not s else False