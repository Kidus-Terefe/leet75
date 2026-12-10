class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        x = ""

        for i in range(min(len(word1), len(word2))):
            x = x + word1[i] + word2[i]

        x = x + word1[len(word2):] + word2[len(word1):]

        return x