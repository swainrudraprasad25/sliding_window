class Solution:
    def maxSumSubarray(self, nums, k):
        total=0
        l=0
        r=0
        n=len(nums)
        if n==1:
            return nums[0]
        max_sum=-1000
        while r<k:
            total+=nums[r]
            r=r+1
        max_sum=total    
        while r<n:
            
            total+=nums[r]
            total-=nums[l]
            max_sum=max(max_sum,total) 
           
            r+=1
            l+=1

        return max_sum

a=Solution()
print(a.maxSumSubarray([1, 12, -5, -6, 50, 3],4))

