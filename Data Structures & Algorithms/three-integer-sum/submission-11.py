class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # res = set(nums)
        out = []
        nums = sorted(nums)
        # print(nums)
        visited = {}
        length = len(nums) - 1
        for i,num in enumerate(nums):
            if num in visited:
                continue
            visited[num] = 1
            left = i + 1
            right = length
            # print("num=",num)
            expected_sum = 0 - num
            # print("sum=",expected_sum)
            while left < right:
                # print(nums[left], nums[right])
                if nums[left] + nums[right] == expected_sum:
                    out.append([num, nums[left], nums[right]])
                    # print("out=",out)
                    left += 1
                    # print(left)
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                elif nums[left] + nums[right] > expected_sum:
                    right -= 1
                else:
                    left += 1
        return out

                    

        # for num in sorted(nums):
        #     res[num] += 1
        # # print(res)
        # for i, num in enumerate(nums):
            
        #     for j in range(i+1,len(nums) -1):
        #         res[(i,j)] = num + nums[j]
        #         k = nums[j]
        #         target = 0 - res[(i,j)]
        #         # print(target)
        #         # print(res)
        #         if res[target]:
        #             idx = tuple(sorted([num,k,target]))

        #             # print(res)
        #             # print("i=",num)
        #             # print("j=",nums[j])
        #             # print("k=",target)
        #             # print("res[i,j]=", res[i,j])
                    
                    
        #             # print("target=",target)
        #             # print("sum=%d + %d + %d" % (target, k, num))
        #             res[num] -= 1
        #             res[k] -= 1
        #             res[target] -= 1
        #             if res[num] >= 0 and res[k] >= 0 and res[target] >= 0 and not res[idx]:
        #                 res[idx] = 1
        #                 out.append([num,k,target])
                    
        #             res[num] += 1
        #             res[k] += 1
        #             res[target] += 1
                
        # return out            
