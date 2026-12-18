from collections import deque
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        q = deque()
        v = set()
        q.append(0)
        v.add(0)
        while q:
            data = q.popleft()
            for i in rooms[data]:
                if i not in v:
                    v.add(i)
                    q.append(i)
        
        if len(v) == len(rooms):
            return True
        else:
            return False
        