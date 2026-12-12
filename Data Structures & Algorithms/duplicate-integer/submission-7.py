class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        matcher = set()
        for num in nums:
            if num in matcher:
                return True
            else:
                matcher.add(num)
        return False

       