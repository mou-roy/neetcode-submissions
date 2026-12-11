from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for str in strs:
            str_sorted = ''.join(sorted(str))
            res[str_sorted].append(str)

        return list(res.values())