class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        seen = bytearray(len(rooms))
        seen[0] = 1

        keys = rooms[0]
        for key in keys:
            if not seen[key]:
                seen[key] = 1
                keys.extend(rooms[key])

        return all(seen)