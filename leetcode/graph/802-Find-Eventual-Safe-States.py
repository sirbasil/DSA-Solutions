class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        reversed_graph = [[] for _ in range(len(graph))]

        for u in range(len(graph)):
            for v in graph[u]:
                reversed_graph[v].append(u)

        indegrees = [0] * len(graph)

        for u in range(len(graph)):
            for v in reversed_graph[u]:
                indegrees[v] += 1

        q = []
        safe = []

        for i in range(len(graph)):
            if indegrees[i] == 0:
                q.append(i)
        while q:
            data = q.pop()
            safe.append(data)
            for i in reversed_graph[data]:
                indegrees[i] -= 1
                if indegrees[i] == 0:
                    q.append(i)

        return sorted(safe)
        
        
        