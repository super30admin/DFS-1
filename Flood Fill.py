#Problem 1

# Store the original color and check if it equals the new color (early return if so).
# Initialize a queue with the starting pixel coordinates.
# Immediately change the starting pixel to the new color.
# While the queue is not empty:
#   Dequeue a pixel.
#   For each of the four neighbors, if it is within bounds and has the original color, change it to the new color and enqueue it.
#  Return the modified image.

#T: O(m*n)
#S: O(m*n), Where m is the number of rows and n is the number of columns in the grid.

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        orig = image[sr][sc]
        if orig == color:
            return image

        m, n = len(image), len(image[0])
        directions = [(0,1), (1, 0), (-1,0), (0, -1)]
        q = deque()
        q.append([sr, sc])
        image[sr][sc] = color

        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if (0 <= row < m and 0 <= col < n and image[row][col] == orig):
                    image[row][col] = color
                    q.append([row, col])

        return image