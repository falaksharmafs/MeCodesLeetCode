class Solution:
    def canFinish(self, numCourses: int, pre: list[list[int]]) -> bool:

        adj = defaultdict(list)
        indegree = [0] * numCourses


        for a,b in pre:
            adj[b].append(a)
            indegree[a]+=1

        que = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                que.append(i)

        count = 0

        while que:
            u = que.popleft()
            count +=1

            for v in adj[u]:
                indegree[v] -=1


                if indegree[v] == 0:
                    que.append(v)  


        return count == numCourses                      

        