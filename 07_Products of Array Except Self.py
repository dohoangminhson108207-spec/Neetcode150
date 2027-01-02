class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        cnt_0,prod=0,1
        for i in nums:
            if i:
                prod *= i
            else:
                cnt_0+=1
        if cnt_0 > 1:return [0 for i in range(len (nums))]
        res =[0 for i in range(len(nums))]
        for i in range(len(res)) :
            if cnt_0:res[i]=0 if nums[i] else prod
            else:
                res[i]=prod//nums[i]
        return res

        