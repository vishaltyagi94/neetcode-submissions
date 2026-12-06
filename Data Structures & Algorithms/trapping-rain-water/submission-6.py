class Solution:
    def trap(self, height: List[int]) -> int:
        # maxWater = 0
        length = len(height)
        maxL = height[0]
        maxR = height[-1]
        L = 0
        R = length - 1
        water = 0
        while L < R:
            # print("L= %d, R = %d" % (L,R))
            # print("maxL= %d, maxR = %d" % (maxL, maxR))
            if maxL < maxR:
                L += 1
                # print(max(0, min(maxL, maxR) - height[L]))
                water += max(0, min(maxL, maxR) - height[L-1])
                maxL = max(maxL, height[L])
                # water += max(0, min(maxL, maxR) - height[L])
                
                
                # print("L= %d, R = %d" % (L,R))
                # print("maxL= %d, maxR = %d" % (maxL, maxR))
                # print(water)
            else:
                R -= 1
                water += max(0, min(maxL, maxR) - height[R+1])
                maxR = max(maxR, height[R])
                # water += max(0, min(maxL, maxR) - height[R])
                
                
                # print("L= %d, R = %d" % (L,R))
                # print("maxL= %d, maxR = %d" % (maxL, maxR))
                # print(water)

                
        return water
            


