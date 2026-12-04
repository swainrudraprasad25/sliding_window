class Solution:
    def minWindow(self, s, t):
        l=0
        r=0
        n=len(s)
        m=len(t)
        if m==0:
            return ""
        min_length=10**9
        count=0
        d={}
        index=-1
        for i in t:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        while r<n:
            if d.get(s[r],0)>0:
                count+=1
            d[s[r]]=d.get(s[r],0)-1    
            while count==m:
                if r-l+1<min_length:
                    min_length=r-l+1
                    index=l
                d[s[l]]+=1
                if d[s[l]]>0:
                    count-=1
                l+=1
            r+=1
        return "" if index==-1 else s[index:index+min_length]                

a=Solution()
print(a.minWindow("ddaaabbca","abc"))