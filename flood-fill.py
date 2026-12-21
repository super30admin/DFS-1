class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        r=len(image)
        c=len(image[0])
        oldcolor=image[sr][sc]
        if oldcolor==color:
            return image
        def dfs(i,j):
            if i<0 or i>=r or j<0 or j>=c or image[i][j]!=oldcolor:
                return
            image[i][j]=color
            dfs(i+1,j)
            dfs(i-1,j) 
            dfs(i,j+1) 
            dfs(i,j-1)
        dfs(sr,sc)
        return image





        