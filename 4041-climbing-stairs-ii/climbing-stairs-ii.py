class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:

        t = [float('inf')] * (n+1)
        t[0] = 0

        for i in range(1,n+1):
            one = float('inf')
            two = float('inf')
            three = float('inf')

            one = t[i-1] + costs[i-1] + 1


            if i >= 2:
                two = t[i-2] + costs[i-1] + 4

            if i >= 3:
                three = t[i-3] + costs[i-1] + 9

            t[i] = min(one,two,three)
        return t[n]            




        