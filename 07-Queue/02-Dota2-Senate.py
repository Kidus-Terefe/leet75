from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r = deque()
        d = deque()
        n = len(senate)

        for i in range(n):
            if senate[i] == "R":
                r.append(i)
            else:
                d.append(i)

        while r and d:
            radiant = r.popleft()
            dire = d.popleft()

            if radiant < dire:
                r.append(radiant + n)
            else:
                d.append(dire + n)

        if r:
            return "Radiant"
        return "Dire"