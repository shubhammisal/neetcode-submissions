class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        count = 0
        res = 0
        nums = sorted(nums)
        i = 0
        curr = nums[0]
        print(nums)

        while i < len(nums):
            
            if nums[i] != curr:
                curr = nums[i]
                res = 0
            while i < len(nums) and nums[i] == curr:
                i +=1
            res +=1
            curr +=1

            count = max(res , count)
            


        return count

        