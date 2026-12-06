"""
01 Arays & Hashing - 04. Group Anagrams
"""
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) # charCount : list of Anagrams

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c)-ord("a")] += 1

            res[tuple(count)].append(s)

        return list(res.values())