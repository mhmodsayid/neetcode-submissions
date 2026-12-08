class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxSize=0
        j=len(heights)-1
        i=0
        while i!=j:
            size=min(heights[i],heights[j])*(j-i)
            if size > maxSize:
                maxSize=size
            if heights[i]>heights[j]:
                j-=1
            else:
                i+=1
        return maxSize