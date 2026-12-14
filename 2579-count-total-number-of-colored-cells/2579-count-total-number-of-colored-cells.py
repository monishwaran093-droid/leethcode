class Solution:
    def coloredCells(self, n: int) -> int:
        k=1
        f=0
        for i in range(n-1):
           f+=4
           k+=f
        return k 