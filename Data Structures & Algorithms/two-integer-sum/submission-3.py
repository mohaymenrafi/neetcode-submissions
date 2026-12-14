class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev_map = {}
        for i in range(len(nums)):
            cur_val = nums[i]
            diff = target - cur_val
            if diff in prev_map:
                return [prev_map[diff], i]
            else:
                prev_map[cur_val] = i
            

