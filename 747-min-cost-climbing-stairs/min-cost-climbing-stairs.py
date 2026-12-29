class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:

        n = len(cost)
        t = [-1] * (n+1)

        def solve(i):
            if i <= 1:
                return 0
            if(t[i] != -1):
                return t[i]


            one = solve(i-1) + cost[i-1]
            two = solve(i-2) + cost[i-2]

            t[i] = min(one,two)

            return t[i]
        return solve(n)             
        