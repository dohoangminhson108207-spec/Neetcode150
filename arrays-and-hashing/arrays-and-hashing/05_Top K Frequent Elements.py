from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictt=defaultdict(int)
        f=[[] for i in range(len(nums)+1)]
        for i in nums:
            dictt[i]= 1 + dictt.get(i, 0)
        for n,c in dictt.items():
            f[c].append(n)
        sol=[]
        for i in range(len(f)-1,0,-1):
            for j in f[i]:
                sol.append(j)
                if len(sol)==k:return sol

                

             
             
