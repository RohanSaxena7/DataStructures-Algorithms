class Solution:
    def bulbSwitch(self, n: int) -> int:
        #after analysing the pattern
        i=1
        while True:
            if n<i*i:
                return i-1
            i+=1
