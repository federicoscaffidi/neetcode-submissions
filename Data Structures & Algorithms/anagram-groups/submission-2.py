class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = dict()

        for string in strs:
            counter = [0] * 26
            for c in string:
                counter[ord(c) - ord('a')] += 1

            groups.setdefault(str(counter), []).append(string)

        res = [value for value in groups.values()]
        return res
        