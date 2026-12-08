class Solution:
    def findAnagrams(self, s, p):
        n=len(s)
        m=len(p)
        d1={}
        for i in p:
            d1[i]=d1.get(i,0)+1 
        l=0
        r=0
        d2={}
        ans=[]
        if n<m:
            return []
        while r<n:
            if s[r] not in d2:
                d2[s[r]]=1
            else:
                d2[s[r]]+=1
            if r-l+1>m:
                d2[s[l]]-=1
                if d2[s[l]]==0:
                    del d2[s[l]]
                l+=1
            if r-l+1==m and d1==d2:
                ans.append(l)
            r+=1
        return ans 
a=Solution()
print(a.findAnagrams("cbaebabacd","abc"))