class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxarea = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            area = abs(l-r)*min(heights[l], heights[r])
            if area > maxarea:
                # print("area=",area)
                # print("maxarea=",maxarea)
                maxL = l
                maxR = r
                maxarea = area
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        return maxarea
