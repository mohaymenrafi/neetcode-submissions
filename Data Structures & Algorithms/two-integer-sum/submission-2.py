class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            cur_val = nums[i]
            rest = target - cur_val
            if rest in seen:
                return [seen[rest], i]
            else:
                seen[cur_val] = i
            

