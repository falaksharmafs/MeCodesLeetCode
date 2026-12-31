class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:

        n = len(graph)
        adj = defaultdict(list)

        indegree = [0] * (n)

        ## making a reverse graph

        for u in range(n):
            for v in graph[u]:
                adj[v].append(u)
                indegree[u] += 1

        que = deque()


        for i in range(n):
            if indegree[i] == 0:
                que.append(i)


        ans = []

        while que:
            node = que.popleft()
            ans.append(node)


            for nei in adj[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    que.append(nei)

        return sorted(ans)                    

        