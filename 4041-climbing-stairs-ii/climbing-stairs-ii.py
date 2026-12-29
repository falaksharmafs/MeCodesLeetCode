class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:

        one = 0
        two = float('inf')
        three = float('inf')

        for i in range(n):
            cost = costs[i]

            curr = min(
                one + cost + 1,
                two + cost + 4,
                three + cost + 9
            )

            three = two
            two = one
            one = curr

        return one