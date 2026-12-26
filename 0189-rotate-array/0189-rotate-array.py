class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k = k%n

        nums1 = nums[:n-k]

        nums[:k] = nums[n-k:]
        nums[k:] = nums1