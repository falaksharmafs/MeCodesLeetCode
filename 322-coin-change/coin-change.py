class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:

        t = [-1] * (amount + 1)

        def solve(a):



            if a == 0:
                return 0
            if a < 0:
                return float('inf')
            if t[a] != -1:
                return t[a]
            ans = float('inf')



            for coin in coins:
                ans = min(ans,1+solve(a-coin))
            t[a] = ans

            return t[a]

        result = solve(amount)

        return -1 if result == float('inf') else result                   


        