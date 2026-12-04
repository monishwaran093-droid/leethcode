import math
class Solution:
    def findGCD(self, nums: list[int]) -> int:
        result=math.gcd(min(nums),max(nums))
        return result