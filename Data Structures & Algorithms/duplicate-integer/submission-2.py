class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        from collections import Counter

        count = Counter(nums)
        for i in count:
            if count[i] > 1:
                return True

        return False