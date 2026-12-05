class Solution:
    def totalFruit(self, fruits):
        length=0
        n=len(fruits)
        l=0
        r=0
        d={}
        while r<n:
            if fruits[r] not in d:
                d[fruits[r]]=1
            else:
                d[fruits[r]]+=1
            if len(d.keys())>2:
                d[fruits[l]]-=1
                if d[fruits[l]]==0:
                    del d[fruits[l]]
                l+=1
            if len(d.keys())<=2:
                length=max(length,r-l+1)      
            r+=1
        return length              

a=Solution()
print(a.totalFruit( [1, 2, 3, 2, 2]))