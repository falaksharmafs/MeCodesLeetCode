class Solution:
    def findOrder(self, n: int, pre: list[list[int]]) -> list[int]:

        adj = defaultdict(list)
        indegree = [0] * (n)

        ##1. adj matrix

        for a,b in pre:
            adj[b].append(a)
            indegree[a]+=1

        ##2.queue making
        que = deque()

        for i in range(n):
            if indegree[i] == 0:
                que.append(i)

        ##3. kahn's algo

        ans = []

        while que:
            u = que.popleft()
            ans.append(u)

            for v in adj[u]:
                indegree[v]-=1

                if indegree[v] == 0:
                    que.append(v)


        if len(ans) == n:
            return ans


        return []        


        