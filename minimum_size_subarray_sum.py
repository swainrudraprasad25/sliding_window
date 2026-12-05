class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        # if n==0:
        #     return 0
        if sum(nums)<target:
            return 0
        l=0
        r=0
        length=float("inf")
        total=0
        if target<0:
            return 0
        while r<n:
            total+=nums[r]
            while total>=target:
                length=min(length,r-l+1)
                total-=nums[l]
                l+=1
            
               
            r+=1
        return 0 if length==float("inf") else length
a=Solution()
print(a.minSubArrayLen(7,[2,3,1,2,4,3]))