class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_upright(g: list[list[int]]) -> int:
            m, n = len(g), len(g[0])
            # Copy grid to avoid mutating the original input
            dp = [row[:] for row in g]
            total = 0
            
            # Traverse bottom-up from the second-to-last row
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1 and dp[r + 1][c] >= 1:
                        dp[r][c] = 1 + min(dp[r + 1][c - 1], dp[r + 1][c + 1])
                        # A pyramid of max height h contributes (h - 1) valid pyramids
                        total += dp[r][c] - 1
                        
            return total

        # Sum upright pyramids and inverse pyramids (by flipping the grid)
        return count_upright(grid) + count_upright(grid[::-1])