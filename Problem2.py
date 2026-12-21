# Time Complexity : O(mxn)
# Space Complexity : O(mxn)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Initiate a queue with all the coordinates that have 0 and set all 1s to -1s to avoid duplicate visits for distance 1.
#          2. For each neighboring cell, update the distance value as parent node value + 1 and append to the queue.
#          3. Since we are doing a BFS style navigation, every time a -1 is found for the first time, it will be updated with shortest distance.

from collections import deque
from typing import Optional
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        dirs = {(-1,0), (1,0), (0,-1), (0,1)}
        q = deque()
        ROWS = len(mat)
        COLS = len(mat[0])
        

        for r in range(ROWS):
            for c in range(COLS):
                if mat[r][c] == 0:
                    q.append((r, c))
                else:
                    mat[r][c] = -1
        
        while q:
            r, c = q.popleft()
            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and mat[nr][nc] == -1:
                    mat[nr][nc] = mat[r][c] + 1
                    q.append((nr, nc))
        
        return mat
                    
#DP solution since the HW topic is DFS but BFS is much cleaner and simpler or two pass DP
# class Solution:
#     def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:

#         ROWS = len(mat)
#         COLS = len(mat[0])
#         res = [[0] * COLS for _ in range(ROWS)]
        
#         def _dfs(r, c):
#             if r > 0 and mat[r-1][c] == 0:
#                 return 1
#             if r < ROWS - 1 and mat[r+1][c] == 0:
#                 return 1
#             if c > 0 and mat[r][c - 1] == 0:
#                 return 1
#             if c < COLS - 1 and mat[r][c + 1] == 0:
#                 return 1

#             top = bottom = left = right = float("inf")

#             if r > 0 and res[r-1][c] != 0:
#                 top = res[r-1][c]
#             if c > 0 and res[r][c-1] != 0:
#                 left = res[r][c-1]
#             if r < ROWS - 1:
#                 if res[r+1][c] == 0:
#                     res[r+1][c] = _dfs(r+1, c)
#                 bottom = res[r+1][c]
#             if c < COLS - 1:
#                 if res[r][c+1] == 0:
#                     res[r][c+1] = _dfs(r, c+1)
#                 right = res[r][c+1]
            
#             min_dist = min(top, bottom, left, right) + 1
#             res[r][c] = min_dist
#             return min_dist

#         for r in range(ROWS):
#             for c in range(COLS):
#                 if mat[r][c] == 1:
#                     res[r][c] = _dfs(r, c)
#         return res