class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph = {i: [] for i in range(n)}

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        q = []
        v = set()
        q.append(source)
        v.add(source)

        while q:
            data = q.pop(0)

            if data == destination:
                return True
            for i in graph[data]:
                if i not in v:
                    v.add(i)
                    q.append(i)
        return False
        