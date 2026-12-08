class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        d={}
        n=len(s)
        l=0
        r=0
        max_len=0
        
        while r<n:
            if s[r] in d:
                if d[s[r]]>=l:
                    l=d[s[r]]+1
                  
            
            d[s[r]]=r        
            length=r-l+1
            max_len=max(max_len,length)
            d[s[r]]=r
            r+=1
        return max_len
a=Solution()
print(a.lengthOfLongestSubstring("abcabcbb"))