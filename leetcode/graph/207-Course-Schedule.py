class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]

        indegree = [0] * numCourses
        for a,b in prerequisites:
            graph[b].append(a)
        
        for u in range(numCourses):
            for v in graph[u]:
                indegree[v] += 1
        q = []
        count = 0
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        while q:   
            data=q.pop(0)
            count += 1
            for i in graph[data]:
                indegree[i]-=1  
                if indegree[i]==0:
                    q.append(i)

        
        return count == numCourses
        
        
        
