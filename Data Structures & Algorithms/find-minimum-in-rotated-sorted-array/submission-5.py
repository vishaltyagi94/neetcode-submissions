class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        smallest = 1001
        while l <= r:
            m = (l+r) // 2
            smallest = min(smallest, nums[m])
            if nums[m] < nums[-1]:
                r = m-1
            elif nums[m] > nums[-1]:
                l = m+1
            else:
                if l == r:
                    break
            
            # if m:
            #     if nums[m] < nums[m-1]:
            #         return m
            #     elif nums[m] > nums[m-1]:
            #         l = m
            # else:
            #     if nums[m] < nums[r]:
                    
            
        return smallest