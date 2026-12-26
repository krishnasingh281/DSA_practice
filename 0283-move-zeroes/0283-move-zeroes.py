class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        # 'j' tracks the position where the next non-zero element should go
        j = 0 
        for i in range(len(nums)):
            if nums[i] != 0:
                # Swap elements
                nums[j], nums[i] = nums[i], nums[j]
                j += 1