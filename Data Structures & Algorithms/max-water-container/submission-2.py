class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxarea = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            area = abs(l-r)*min(heights[l], heights[r])
            # print("area=",area)
            # print("maxarea=",maxarea)
            # print("left=",heights[l])
            # print("right=",heights[r])
            if area > maxarea:
                # maxL = l
                # maxR = r
                maxarea = area
            if heights[l] < heights[r]:
                l += 1
                # print("leftid=",l)
            else:
                r -= 1
                # print("rightid=",r)
        return maxarea
