from collections import defaultdict 
class Solution:

    def isAnagram(self, s: str, t: str) -> bool:
       if len(s)!=len(t):return False
       else:
        dict2=defaultdict(int)
        dict1=defaultdict(int)
        seen=set()
        for i in s:
            seen.add(i)
        for i in t:
            if i not in seen:return False
        for i in s:
            dict1[i]+=1
        for i in t:
            dict2[i]+=1
        for key,value in dict1.items():
            if dict1[key] !=  dict2[key]:return False
        return True


             
        