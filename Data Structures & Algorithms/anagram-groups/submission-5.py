class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = dict()

        for string in strs:
            counter = [0] * 26
            for c in string:
                counter[ord(c) - 97] += 1

            groups.setdefault(str(counter), []).append(string)

        return list(groups.values())
        