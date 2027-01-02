class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        flips = 0

        while a or b or c:
            bit_a = a & 1
            bit_b = b & 1

            if c & 1:
                if not bit_a and not bit_b:
                    flips += 1
            else:
                flips += bit_a + bit_b

            a >>= 1
            b >>= 1
            c >>= 1

        return flips
