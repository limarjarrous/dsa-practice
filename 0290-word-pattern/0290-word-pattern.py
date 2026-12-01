class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        pattern_map = {}
        
        if len(words) != len(pattern):
            return False
        
        for char, word in zip(pattern, words):
            if char in pattern_map and pattern_map[char] != word:
                return False
            if word in pattern_map.values() and char not in pattern_map:
                return False
            
            pattern_map[char] = word

        return True