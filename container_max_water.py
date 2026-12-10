class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """

        n=len(height)
        max_water=0
        l=0
        r=n-1
        while l<r:
            width=r-l
            length=min(height[l],height[r])
            max_water=max(max_water,width*length)
            if height[l]<height[r]:
                l+=1
            elif height[l]>height[r]:
                r-=1
            else:
                l+=1
        return max_water
a=Solution()
print(a.maxArea( [1,8,6,2,5,4,8,3,7]))