#Problem 2

# Initialize dimensions, directions, and queue.
# Every 0 already has distance 0 to itself, so all 0s act as simultaneous starting points.
# Marking 1s as -1 gives us a clear way to tell which cells haven't been reached yet.
# Pop cells from the queue and expand to unvisited neighbors.
# Return the updated matrix.

#T: O(m*n)
#S: O(m*n), Where m is the number of rows and n is the number of columns in the matrix.

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        rows, cols = len(mat), len(mat[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        queue = deque()

        for i in range(rows):
            for j in range(cols):
                if mat[i][j] == 0:
                    queue.append((i, j))
                else:
                    mat[i][j] = -1

        while queue:
                row, col = queue.popleft()
                for dr, dc in directions:
                    new_row, new_col = row + dr, col + dc

                    if 0 <= new_row < rows and 0 <= new_col < cols and mat[new_row][new_col] == -1:
                        mat[new_row][new_col] = mat[row][col] + 1
                        queue.append((new_row, new_col))

        return mat