class Solution:
    def trap(self, height: List[int]) -> int:
        # maxWater = 0
        length = len(height)
        maxL = [0]*length
        maxR = [0]*length
        maxWater = []
        for i in range(1, length):
            maxL[i] = max(height[i-1],maxL[i-1])
        # print(maxL)
        for i in range(length-2,-1, -1):
            maxR[i] = max(height[i+1], maxR[i+1])
        # print(maxR)
        for i in range(length):
            calc = min(maxL[i], maxR[i]) - height[i]
            maxWater.append(calc if calc>0 else 0)
        
        return sum(maxWater)
        # water = 0
        # for i in range(1, len(height)-2):
        #     lb = 
        #     print(maxL)
            
        #     water = min(height[maxL], height[maxR]) - height[i]
        #     maxWater += water if water > 0 else 0
        #     print(water)
        #     print(maxWater)



        # return maxWater