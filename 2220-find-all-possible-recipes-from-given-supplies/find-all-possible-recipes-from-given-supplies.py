class Solution:
    def findAllRecipes(self, recipes: list[str], ingredients: list[list[str]], supplies: list[str]) -> list[str]:

        adj = defaultdict(list)
        indegree={}

        for r,i in zip(recipes,ingredients):
            indegree[r] = len(i)

            for item in i:
                adj[item].append(r) 

        que = deque(supplies)


        ans = []

        while que:

            item = que.popleft()

            for r in adj[item]:
                indegree[r] -= 1

                if indegree[r] == 0:
                    que.append(r)
                    ans.append(r)

        return ans            


        
        