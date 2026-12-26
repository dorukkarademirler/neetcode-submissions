class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        result = 0
        def helper(row, col):
            if grid[row][col] == '1':
                grid[row][col] = '0'
                if row - 1 >= 0:
                    helper(row-1, col)
                if col - 1 >= 0:
                    helper(row, col-1)
                if row + 1 < len(grid):
                    helper(row + 1, col)
                if col + 1 < len(grid[0]):
                    helper(row, col + 1)


        for i in range(len(grid)):
            for z in range(len(grid[0])):
                if grid[i][z] == '1':
                    result += 1
                    helper(i, z)
        return result