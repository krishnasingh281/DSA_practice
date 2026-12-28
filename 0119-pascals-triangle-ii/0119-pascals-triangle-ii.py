class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        res = [[1]]
        for i in range(1,rowIndex+1):
            row = [1]
            prev = res[-1]
            for j in range(1,len(prev)):
                row.append(prev[j-1]+prev[j])
            row.append(1)
            res.append(row)
        return res[-1]