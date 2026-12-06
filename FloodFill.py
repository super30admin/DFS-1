class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        rows, cols = len(image), len(image[0])
        original = image[sr][sc]

        if original == color:
            return image

        def dfs(r, c):
            image[r][c] = color

            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and 0 <= nc < cols
                        and image[nr][nc] == original):
                    dfs(nr, nc)

        dfs(sr, sc)
        return image

# Time Complexity: O(m * n)
# Space Complexity: O(m * n) due to recursion stack