class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        indexed = sorted((val, idx) for idx, val in enumerate(nums))
        i = 0
        j = len(indexed) - 1
        res = []
        while i < j:
            sum1 = indexed[i][0] + indexed[j][0]
            if sum1 < target:
                i += 1
            elif sum1 > target:
                j -= 1
            else:
                res.append(indexed[i][1])
                res.append(indexed[j][1])
                break

        return res