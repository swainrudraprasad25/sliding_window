class Solution:
    def threeSumClosest(self, nums,target):
        n=len(nums)
        nums=sorted(nums)
        ans=nums[0]+nums[1]+nums[2]
        for i in range(n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l=i+1
            r=n-1
            
            
            while l<r:
                total=nums[i]+nums[l]+nums[r]
                if abs(total-target)<abs(ans-target):
                    ans=total
                if total>target:
                    r-=1
                    
                elif total<target:
                    l+=1
                else:
                    return total       
        return ans

a=Solution()
print(a.threeSumClosest([-1, 2, 1, -4],1))