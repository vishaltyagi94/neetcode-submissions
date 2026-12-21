class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Flow:
        # 1. Store maxarea.
        # 2. Compare area of current bar greater than maxarea, pop all bars.
        # 3. Current bar's area no greater than maxarea, continue adding bars.
        
        stack = []
        maxarea = 0
        n = len(heights)
        for i in range(n):
            count = i
            while stack and stack[-1][1] > heights[i]:
                # print(stack)
                # print(heights[i])
                # print(heights[:i+1])
                area = stack.pop()
                # print("popped=",area)
                count = area[0]
                area = (i-area[0]) * area[1]
                # print("i=",i)
                # print("count=",count)
                # print("area=",area)
                maxarea = max(maxarea, area)
                # print("maxarea=",maxarea)
            # print("count outside while=", count)
            # print("i - count=", i-count)
            # print("height=", heights[i])
            stack.append((count,heights[i]))
        # print(stack)
        while stack:
            area = stack.pop()
            area = (n-area[0])*area[1]
            maxarea = max(area, maxarea)
        return maxarea

            
        






















        
        
        
        
        # maxheight = []
        # minarea = min(heights)*len(heights)
        # maxstack = []
        # l = 1
        # for i, h in enumerate(heights):
        #     if maxheight:
        #         maxheight.append(min(h, maxheight[-1]))
        #     else:
        #         maxheight.append(h)
        #     newarea = l * maxheight[-1]
        #     minarea = max(h, minarea)
        #     while maxheight and newarea <= minarea:
                 
        #         maxheight.pop()
        #         newminheight = maxheight[-1]
        #         newarea = newminheight * len(maxstack)
        #     maxheight.append(h)
        #     maxstack.append(h)
        # print(minarea)
        # print(maxstack)
        # print(maxheight)
            