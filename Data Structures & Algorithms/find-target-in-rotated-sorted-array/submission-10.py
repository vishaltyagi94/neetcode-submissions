class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        
        while l < r:
            m = (l+r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        
        pivot = l
        # print(l,r)
        l = 0
        r = len(nums) - 1
        if target <= nums[-1] and target >= nums[pivot]:
            l = pivot
        else:
            r = pivot - 1

        while l <= r:
            m = (l+r) // 2
            if nums[m] == target:
                return m
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        return -1


        # if r == 0:
        #     return 0 if nums[r] == target else -1
        # while l < r:
        #     if nums[l] < nums[r]:
        #         break
        #     m = (l+r) // 2
        #     if nums[m] >= nums[l]:
        #         l = m + 1
        #     else:
        #         r = m - 1

        # print("print=",(l, r))

        # r = len(nums) - 1
        # if target > nums[r]:
        #     r = max(0, l - 1)
        #     l = 0
        
        # while l <= r:
        #     m = (l+r) // 2 
        #     if nums[m] == target:
        #         return m
        #     if target < nums[m]:
        #         r = m - 1
        #     else:
        #         l = m + 1
            
        # return -1