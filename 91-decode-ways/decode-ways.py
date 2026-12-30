class Solution:
    def numDecodings(self, s: str) -> int:

        n = len(s)
        t = [-1] * n

        def solve(i):

            if i == n:
                return 1

            if s[i] == '0':
                return 0

            if t[i] != -1:
                return t[i]

            one = solve(i + 1)

            two = 0

            if i + 1 < n:
                num = (ord(s[i]) - 48) * 10 + (ord(s[i+1]) - 48)

                if num <= 26:
                    two = solve(i + 2)

            t[i] = one + two

            return t[i]

        return solve(0)