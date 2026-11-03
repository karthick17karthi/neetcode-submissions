class Solution:
    def climbStairs(self, n: int) -> int:
        o=1
        t=1
        for i in range(n-1):
            temp=o
            o=o+t
            t=temp
        return o