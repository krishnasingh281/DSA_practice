class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = [[1]]
        for i in range(1,numRows):
            lr = res[-1]
            cr = [1]
            for j in range(1,len(lr)):
                cr.append(lr[j-1] + lr[j])
            cr.append(1)
            res.append(cr)
        return res