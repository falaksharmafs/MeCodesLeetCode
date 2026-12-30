class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:

        m = max(nums)

        points = [0] * (m + 1)

        for n in nums:
            points[n] += n

        t = [-1] * (m + 1)

        def solve(i):

            if i > m:
                return 0

            if t[i] != -1:
                return t[i]

            take = points[i] + solve(i + 2)
            skip = solve(i + 1)

            t[i] = max(take, skip)

            return t[i]

        return solve(0)