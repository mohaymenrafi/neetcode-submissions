class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        idx = 0
        while idx < len(nums):
            if val == nums[k]:
                nums.pop(k)
                nums.append('—')
            else:
                k += 1
            idx += 1
        return k

        