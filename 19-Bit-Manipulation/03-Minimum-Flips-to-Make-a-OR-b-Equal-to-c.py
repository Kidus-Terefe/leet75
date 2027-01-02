class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        wrong = (a | b) ^ c
        both = a & b & wrong

        return wrong.bit_count() + both.bit_count()
