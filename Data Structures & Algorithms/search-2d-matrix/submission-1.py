class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix)- 1
        while left <= right:
            middle = (left + right) // 2
            if matrix[middle][-1] < target:       # whole row is too small
                left = middle + 1
            elif matrix[middle][0] > target:      # whole row is too big
                right = middle - 1
            else:                                 # first <= target <= last
                break                             # target can only be in this row
        left = 0
        right = len(matrix[middle]) - 1
        midROW = middle
        print(midROW)
        print(len(matrix[middle]))
        while left <= right:
            middle = (left + right) // 2
            if matrix[midROW][middle] < target:
                left = middle + 1
            elif matrix[midROW][middle] > target:
                right = middle - 1
            elif matrix[midROW][middle] == target:
                return True
        return False