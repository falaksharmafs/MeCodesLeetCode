class Solution:
    def tribonacci(self, n: int) -> int:
        t = [-1] * (n+1)

        def solve(i):
            if i == 0:
                return 0
            if i <= 2:
                return 1
            if t[i] != -1:
                return t[i]


            one = solve(i-1)
            two = solve(i-2)
            three = solve(i-3)

            t[i]=(one+two+three)

            return t[i]
        return solve(n)    


        