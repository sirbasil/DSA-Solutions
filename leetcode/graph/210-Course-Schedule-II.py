class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = [[] for _ in range(numCourses)]

        indegree = [0] * numCourses
        for a,b in prerequisites:
            graph[b].append(a)
        
        for u in range(numCourses):
            for v in graph[u]:
                indegree[v] += 1
        q = []
        ans = []
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        while q:   
            data=q.pop(0)
            ans.append(data)
            for i in graph[data]:
                indegree[i]-=1  
                if indegree[i]==0:
                    q.append(i)

        
        return ans if len(ans) == numCourses else []
        