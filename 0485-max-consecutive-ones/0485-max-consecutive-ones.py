class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        count = []
        counts = 0
        for i in range(0,len(nums)):
            if nums[i] == 1:
                counts = counts + 1
            if nums[i] == 0 or i == (len(nums)-1):
                count.append(counts)
                counts = 0
        return max(count)