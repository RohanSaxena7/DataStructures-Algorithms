"""
Problem: LC 319 - Bulb Switcher
Section: Math & Brainteasers
Pattern: Divisor Pairing -> Perfect Squares (1, 4, 9, 16, ...)
Tags: Parity, Math, Company-tagged
Trick: Only bulbs with an odd number of divisors (perfect squares) stay ON.
       Count how many squares fit inside n by stopping at the first i where n < i*i and returning i - 1.
Complexity: Time O(sqrt(n)) | Space O(1)
O(1) Interview Follow-Up: return math.isqrt(n)
"""

class Solution:
    def bulbSwitch(self, n: int) -> int:
        i = 1
        while True:
            if n < i * i:      # first square that overshoots n -> answer is i - 1
                return i - 1
            i += 1
