class Solution:
    def isToeplitzMatrix(self, matrix: list[list[int]]) -> bool:
        d={}
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                key=i-j
                if key not in d:
                    d[key]=[]
                d[key].append(matrix[i][j])
        for key in d:
            if len(set(d[key]))!=1:
                return False
        return True
