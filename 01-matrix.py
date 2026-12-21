class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        dirs=[[-1,0],[1,0],[0,1],[0,-1]]
        m=len(mat)
        n=len(mat[0])
        q=deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    q.append([i,j])
                else:
                    mat[i][j] *=-1
        dist=1
        while q:
            size=len(q)
            for _ in range(size):
                curr=q.popleft()
                for dir in dirs:
                    r=curr[0]+dir[0]
                    c=curr[1]+dir[1]
                    if 0<=r<m and 0<=c<n and mat[r][c]==-1:
                        q.append([r,c])
                        mat[r][c]=dist
            dist+=1
        return mat
        

        