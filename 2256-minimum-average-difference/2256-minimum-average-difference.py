
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        a = []

        for i in range(len(nums)):
            left += nums[i]
            right = total - left

            x = left // (i+1)

            if i == len(nums)-1:
                y = 0
            else:
                y = right // (len(nums)-i-1)

            a.append(abs(x-y))

        return a.index(min(a))
