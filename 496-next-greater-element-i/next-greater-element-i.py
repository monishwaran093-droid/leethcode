class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        a=[-1]*len(nums1)
        for i in range(len(nums1)):
            index=nums2.index(nums1[i])
            for j in range(index,len(nums2)):
                if nums2[j]>nums1[i]:
                     a[i]=nums2[j]
                     break
        return a