class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dictt={}
        for ind,num in enumerate(nums):
            j=target-num
            if j in dictt:return [dictt[j],ind]
            dictt[num]=ind
        