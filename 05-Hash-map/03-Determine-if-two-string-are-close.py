class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False

        a = {}
        b = {}

        for char in word1:
            if char in a:
                a[char] += 1
            else:
                a[char] = 1

        for char in word2:
            if char in b:
                b[char] += 1
            else:
                b[char] = 1

        for char in a:
            if char not in b:
                return False

        return sorted(a.values()) == sorted(b.values())