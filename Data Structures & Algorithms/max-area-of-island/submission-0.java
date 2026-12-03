class Solution {
    public int maxAreaOfIsland(int[][] grid) {
        int rows = grid.length;
        int cols = grid[0].length;
        int maxArea = 0;

        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                if (grid[r][c] == 1) {
                    int area = dfs(grid, r, c, rows, cols);
                    maxArea = Math.max(maxArea, area);
                }
            }
        }

        return maxArea;
    }

    private int dfs(int[][] grid, int r, int c, int rows, int cols) {
        // Out of bounds or water / already visited
        if (r < 0 || r >= rows || c < 0 || c >= cols || grid[r][c] == 0) {
            return 0;
        }

        // Mark current land cell as visited so it isn't double-counted
        grid[r][c] = 0;

        int area = 1;
        area += dfs(grid, r + 1, c, rows, cols); // Down
        area += dfs(grid, r - 1, c, rows, cols); // Up
        area += dfs(grid, r, c + 1, rows, cols); // Right
        area += dfs(grid, r, c - 1, rows, cols); // Left

        return area;
    }
}