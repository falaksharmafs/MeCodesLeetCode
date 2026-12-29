class Solution:
    def climbStairs(self, n: int) -> int:

        t = [-1]*46

        def solve(n):

            if n < 0:
                return 0
            if n == 0:
                return 1
            if t[n] != -1:
                return t[n]
            onestep = solve(n-1)
            twostep = solve(n-2)      

            t[n]= onestep + twostep

            return t[n]  
        return solve(n)    
        