from bisect import bisect_left

class Solution:
    def successfulPairs(self, spells, potions, success):
        potions.sort()
        n = len(potions)
        answer = []

        for spell in spells:
            target = (success + spell - 1) // spell
            index = bisect_left(potions, target)
            answer.append(n - index)

        return answer