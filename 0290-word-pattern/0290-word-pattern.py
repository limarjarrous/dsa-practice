class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        pattern_map = {}
        words_map = {}
        
        if len(words) != len(pattern):
            return False
        
        for i in range(len(pattern)):
            char = pattern[i]
            word = words[i]
            if char in pattern_map and pattern_map[char] != word:
                return False
            elif word in words_map and words_map[word] != char:
                return False
            else:
                pattern_map[char] = word
                words_map[word] = char

        return True