"""
Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target.
"""

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        l = len(nums)
        for i in range(l):
            for j in range(i+1,l):
                if nums[i] + nums[j] == target: 
                    return [i, j]    
            