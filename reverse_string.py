class Solution:
    def reverseString(self, s):
        n=len(s)
        if n==0:
            return ""
       
        result=""
        for r in range(n-1,-1,-1):
            result+=s[r]
            
        return result   
a=Solution()
print(a.reverseString("hello"))