# Time Complexity : O(mxn)
# Space Complexity : O(min(m,n))
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Do a BFS starting from the given coordinates.
#          2. At each neighbor, check if it's within boundaries and has the same color as the original. Update the color and append to the queue. Updating here avoids duplicate appends to queue.
#          3. Return the updated image matrix

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        dirs = {(1,0), (-1,0), (0,1), (0,-1)}
        ROWS = len(image)
        COLS = len(image[0])
        ogColor = image[sr][sc]

        if ogColor == color:
            return image

        q = deque([(sr, sc)])
        image[sr][sc] = color

        while q:
            r, c = q.popleft()

            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < ROWS and 0 <= nc < COLS and image[nr][nc] == ogColor:
                    q.append((nr,nc))
                    image[nr][nc] = color
    
        return image
