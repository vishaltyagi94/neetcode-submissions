class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = dict()
        for first_idx, first_val in enumerate(nums):
            new_target = target - first_val
            if new_target in num_dict:
                return [num_dict[new_target], first_idx]
            else:
                num_dict[first_val] = first_idx