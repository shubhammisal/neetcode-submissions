class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        l = 0

        for n in s:
            if (n - 1) not in s:
                le =1

                while (n + le) in s:
                    le +=1
            
                l = max(l , le)

        return l
        