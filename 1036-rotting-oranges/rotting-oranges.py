class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        que = deque()
        fresh = 0

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    que.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1

        directions = [(0,1),(1,0),(0,-1),(-1,0)]

        minute = 0

        while que and fresh:

            for _ in range(len(que)):

                r,c = que.popleft()

                for dr,dc in directions:
                    nr = dr + r
                    nc = dc + c



                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:

                        grid[nr][nc]=2
                        fresh-=1
                        

                        que.append((nr,nc))
            minute +=1


        return minute if fresh == 0 else -1                

        