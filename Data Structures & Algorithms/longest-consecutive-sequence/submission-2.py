class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        numset = set(nums)
        longest = 0
        for n in numset:
            if (n-1) not in numset:
                length = 1
                while n+length in numset:
                    length += 1
                longest = max(length, longest)
        return longest
        # con_seq= {}
        # numset = sorted(set(nums))
        # max_L = 0
        # streak = 0
        # for i in numset:
        #     curr = i
        #     streak += 1
        #     max_L = max(streak, max_L)
        #     # print("curr=",curr)
        #     # print("max_L=",max_L)
        #     # print("streak=",streak)
            
        #     if curr+1 in numset:
        #         continue
        #     else:
        #         streak = 0
        # # print(con_seq)

        
        # return max_L
            