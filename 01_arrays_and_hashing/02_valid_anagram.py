"""
01 Arays & Hashing - 2. Valid Anagram
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s.lower()) == Counter(t.lower())

        
