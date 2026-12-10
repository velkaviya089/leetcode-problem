# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findMode(self, root: TreeNode | None) -> list[int]:
        count={}
        def dfs(node):
            if not node:
                return
            count[node.val]=count.get(node.val,0)+1
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        max_count=max(count.values())
        result=[]
        for key,value in count.items():
            if value==max_count:
                result.append(key)
        return result