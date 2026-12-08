class Solution:
    def maxSatisfied(self, customers, grumpy, minutes):
        n=len(customers)
        l=0
        r=0
        base=0
        extra=0
        max_extra=0
        while r<n:
            if grumpy[r]==0:
                base+=customers[r]
            else:
                extra+=customers[r]
            
            if r-l+1>minutes:
                if grumpy[l]==1:
                    extra-=customers[l]
                l+=1
            max_extra=max(extra,max_extra)
            r+=1
        return base+max_extra
a=Solution()
print(a.maxSatisfied([1, 0, 1, 2, 1, 1, 7, 5],[0, 1, 0, 1, 0, 1, 0, 1],3))