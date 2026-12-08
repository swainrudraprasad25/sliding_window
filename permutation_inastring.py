class Solution:
    def checkInclusion(self, s1, s2):
        n=len(s1)
        m=len(s2)
        d1={}
        for i in s1:
            d1[i]=d1.get(i,0)+1 
        l=0
        r=0
        d2={}
        
        if n>m:
            return False
        while r<m:
            if s2[r] not in d2:
                d2[s2[r]]=1
            else:
                d2[s2[r]]+=1
            if r-l+1>n:
                d2[s2[l]]-=1
                if d2[s2[l]]==0:
                    del d2[s2[l]]
                l+=1
            if r-l+1==n and d1==d2:
                return True
            r+=1
        return False 
a=Solution()
print(a.checkInclusion("ab","eidbaooo"))