class Solution:
    def rob(self, nums: list[int]) -> int:

        t = [-1] * (len(nums)+1)
        def solve(i):
            
            if i>=len(nums):
                return 0
            if t[i] != -1:
                return t[i]


            rob = nums[i] + solve(i+2)

            skip = solve(i+1)

            t[i] = max(rob,skip)

            return t[i]


        return solve(0)            
        