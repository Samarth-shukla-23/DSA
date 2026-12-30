class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
       

class Solution(object):
    def spiralOrder(self, matrix):
        if not matrix or not matrix[0]:
            return []

        res = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:

            # Top row
            res.extend(matrix[top][left:right+1])
            top += 1

            # Right column
            if top <= bottom:
                for j in range(top, bottom + 1):
                    res.append(matrix[j][right])
            right -= 1

            # Bottom row
            if top <= bottom and left <= right:
                res.extend(matrix[bottom][left:right+1][::-1])
                bottom -= 1

            # Left column
            if left <= right and top <= bottom:
                for i in range(bottom, top-1, -1):
                    res.append(matrix[i][left])
                left += 1

        return res


