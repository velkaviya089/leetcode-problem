"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def dfs(r,c,n):
            same=True
            val=grid[r][c]
            for i in range(r, r+n):
                for j in range(c, c+n):
                    if grid[i][j]!=val:
                        same=False
                        break
            if same:
                return Node(val==1, True)
            half=n//2
            topLeft=dfs(r,c,half)
            topRight=dfs(r,c+half,half)
            bottomLeft=dfs(r+half,c,half)
            bottomRight=dfs(r+half,c+half,half)
            return Node(
                True,False,
                topLeft,topRight,
                bottomLeft,bottomRight
            )
        return dfs(0,0,len(grid))