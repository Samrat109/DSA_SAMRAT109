#Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

#An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. 
# You may assume all four edges of the grid are all surrounded by water.

 class Solution(object):
    def numIslands(self, grid):

        rows = len(grid)
        cols = len(grid[0])

        count = 0

        def dfs(row, col):

            # Boundary conditions
            if row < 0 or col < 0 or row >= rows or col >= cols:
                return

            # Stop if water
            if grid[row][col] == "0":
                return

            # Mark visited
            grid[row][col] = "0"

            # Explore 4 directions
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        # Traverse entire grid
        for row in range(rows):
            for col in range(cols):

                if grid[row][col] == "1":

                    count += 1

                    dfs(row, col)

        return count