from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dictt=defaultdict(list)
        for i in strs:
            if tuple(sorted(i)) not in dictt:
                dictt[tuple(sorted(i))]=[]
                dictt[tuple(sorted(i))].append(i)
            else:dictt[tuple(sorted(i))].append(i)
        return list(dictt.values())