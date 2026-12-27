class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        num_dict = {}
    
        for num in nums:
            num_dict[num] = True
    
        for i in range(n + 1):
            if i not in num_dict:
                return i